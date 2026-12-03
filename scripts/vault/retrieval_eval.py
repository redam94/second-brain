#!/usr/bin/env python3
"""Measure how well search.py finds the right note for a set of questions.

    python3 scripts/vault/retrieval_eval.py

Each line of _meta/retrieval-eval/questions.jsonl is one question:
{"q": "...", "gold": ["Research/.../Note.md", ...], "kind": "paraphrase" | "keyword"}.
A question is answered at rank r when the best-ranked of its gold notes is the
r-th result. Reported: recall@1, @5, @10 and mean reciprocal rank, overall and
by kind, for the full search and for a title-only baseline (the same ranking
restricted to titles, aliases and file names, without alias expansion), so the
gain from full-text search is visible.

Exit status: 0 when the evaluation ran, 2 when the question file is missing or
malformed or names a gold note that does not exist.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import search

QUESTIONS_FILE = "_meta/retrieval-eval/questions.jsonl"
KINDS = ("paraphrase", "keyword")
CUTOFFS = (1, 5, 10)
SYSTEMS = ("search", "title-only")
MAX_MISSES_SHOWN = 15


class QuestionError(Exception):
    """The question file cannot be used."""


def load_questions(path: Path, index: search.Index, root: Path) -> list[dict]:
    """Read and validate the question file against the searchable notes."""
    if not path.is_file():
        raise QuestionError(f"question file not found: {path}")
    searchable = {doc.rel for doc in index.pool()}
    questions = []
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        where = f"{path.name} line {lineno}"
        try:
            row = json.loads(line)
        except ValueError as exc:
            raise QuestionError(f"{where}: invalid JSON ({exc})") from exc
        if not isinstance(row, dict) or not isinstance(row.get("q"), str) or not row["q"].strip():
            raise QuestionError(f"{where}: \"q\" must be a non-empty string")
        gold = row.get("gold")
        if not isinstance(gold, list) or not gold or not all(isinstance(g, str) for g in gold):
            raise QuestionError(f"{where}: \"gold\" must be a non-empty list of note paths")
        if row.get("kind") not in KINDS:
            raise QuestionError(f"{where}: \"kind\" must be one of {', '.join(KINDS)}")
        for rel in gold:
            if not (root / rel).is_file():
                raise QuestionError(f"{where}: gold path does not exist: {rel}")
            if rel not in searchable:
                raise QuestionError(f"{where}: gold path is not a searchable note: {rel}")
        questions.append({"q": row["q"].strip(), "gold": gold, "kind": row["kind"]})
    if not questions:
        raise QuestionError(f"{path}: no questions")
    return questions


def first_gold_rank(results: list, gold: list[str]) -> int | None:
    return next((r.rank for r in results if r.path in gold), None)


def summarise(ranks: list[int | None], cutoffs: tuple[int, ...]) -> dict:
    n = len(ranks)
    row: dict = {"n": n}
    for cutoff in cutoffs:
        row[f"recall@{cutoff}"] = sum(1 for r in ranks if r is not None and r <= cutoff) / n if n else 0.0
    row["mrr"] = sum(1 / r for r in ranks if r is not None) / n if n else 0.0
    return row


def evaluate(index: search.Index, questions: list[dict], k: int = 10) -> dict:
    """Score both systems. The ranking is read to depth max(k, 10)."""
    cutoffs = tuple(sorted({*CUTOFFS, k}))
    depth = max(cutoffs)
    details = []
    for question in questions:
        full = index.search(question["q"], k=depth).results
        title = index.search(question["q"], k=depth, fields=search.TITLE_FIELDS, expand=False).results
        details.append({
            **question,
            "rank": first_gold_rank(full, question["gold"]),
            "title_rank": first_gold_rank(title, question["gold"]),
            "top": full[0].path if full else None,
        })
    systems = {}
    for system, key in zip(SYSTEMS, ("rank", "title_rank")):
        systems[system] = {"overall": summarise([d[key] for d in details], cutoffs)}
        for kind in KINDS:
            systems[system][kind] = summarise([d[key] for d in details if d["kind"] == kind], cutoffs)
    return {"questions": len(questions), "notes": len(index.pool()), "k": k, "cutoffs": list(cutoffs),
            "systems": systems, "details": details}


def render(report: dict) -> str:
    kinds = ("overall", *KINDS)
    columns = [f"recall@{c}" for c in report["cutoffs"]] + ["mrr"]
    counts = report["systems"]["search"]
    per_kind = ", ".join(f"{counts[kind]['n']} {kind}" for kind in KINDS)
    lines = [f"{report['questions']} questions ({per_kind}) against {report['notes']} notes", ""]
    header = ["system", "kind", "n"] + [f"R@{c}" for c in report["cutoffs"]] + ["MRR"]
    rows = [header]
    for system in SYSTEMS:
        for kind in kinds:
            stats = report["systems"][system][kind]
            rows.append([system, kind, str(stats["n"])] + [f"{stats[c]:.3f}" for c in columns])
    for kind in kinds:
        full, base = report["systems"]["search"][kind], report["systems"]["title-only"][kind]
        rows.append(["gain", kind, str(full["n"])] + [f"{full[c] - base[c]:+.3f}" for c in columns])
    widths = [max(len(row[i]) for row in rows) for i in range(len(header))]
    for row in rows:
        lines.append("  ".join(cell.ljust(width) if i < 2 else cell.rjust(width)
                               for i, (cell, width) in enumerate(zip(row, widths))).rstrip())
    depth = max(report["cutoffs"])
    misses = [d for d in report["details"] if d["rank"] is None]
    lines += ["", f"Not in the top {depth} of search: {len(misses)}"]
    for miss in misses[:MAX_MISSES_SHOWN]:
        lines.append(f"  [{miss['kind']}] {miss['q']}")
        lines.append(f"      gold: {miss['gold'][0]}" + (f" (+{len(miss['gold']) - 1} more)" if len(miss["gold"]) > 1 else ""))
    if len(misses) > MAX_MISSES_SHOWN:
        lines.append(f"  ... and {len(misses) - MAX_MISSES_SHOWN} more (see --json)")
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Score search.py against the retrieval question set: recall@1/5/10 and MRR, "
                    "overall and by kind, for the full search and a title-only baseline.",
        epilog="Exit status: 0 when the evaluation ran, 2 on a missing or malformed question file "
               "or a gold path that does not exist.")
    parser.add_argument("--root", type=Path, default=None, metavar="PATH", help="vault root (default: found from the current directory)")
    parser.add_argument("--questions", type=Path, default=None, metavar="FILE",
                        help=f"question file (default: {QUESTIONS_FILE} under the vault root)")
    parser.add_argument("-k", type=int, default=10, metavar="N",
                        help="also report recall@N and rank to depth max(N, 10) (default 10)")
    parser.add_argument("--json", action="store_true", help="machine-readable output, with the rank of every question")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.k < 1:
        parser.error("-k must be at least 1")
    root = search.resolve_root(parser, args.root)
    index = search.load_index(root)
    try:
        questions = load_questions(args.questions or root / QUESTIONS_FILE, index, root)
    except QuestionError as exc:
        print(f"retrieval_eval: {exc}", file=sys.stderr)
        return 2
    report = evaluate(index, questions, args.k)
    if args.json:
        json.dump(report, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
    else:
        sys.stdout.write(render(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
