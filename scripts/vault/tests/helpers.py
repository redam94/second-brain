"""Test helpers shared by every test module in scripts/vault/tests."""
from __future__ import annotations

import tempfile
from pathlib import Path


def make_vault(files: dict[str, str | bytes]) -> Path:
    """Create a throwaway vault outside the worktree and return its root.

    Keys are vault-relative paths. _Vault_Index.md is added when missing so
    vault_root() recognises the directory.
    """
    root = Path(tempfile.mkdtemp(prefix="vault-test-")).resolve()
    files = {"_Vault_Index.md": "# Vault\n", **files}
    for rel, content in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            p.write_bytes(content)
        else:
            p.write_text(content, encoding="utf-8")
    return root


def note(title: str = "Note", body: str = "Body.\n", **fields) -> str:
    """A minimal valid research note; keyword arguments override frontmatter fields."""
    import yaml

    fm = {
        "title": title,
        "tags": ["source/ingested", "topic/test", "type/concept", "doc/paper"],
        "source": "[[raw/paper.pdf]]",
        "source_location": "Sec. 1",
        "date_ingested": "2026-01-01",
        "doc_type": "paper",
        "depends_on": [],
        "used_by": [],
        "aliases": [],
    }
    fm.update(fields)
    fm = {k: v for k, v in fm.items() if v is not ...}
    return "---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True) + "---\n\n# " + title + "\n\n" + body
