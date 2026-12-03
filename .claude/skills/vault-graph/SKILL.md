---
name: vault-graph
description: "Perform graph analysis and structure optimization on the Obsidian vault knowledge graph. Use when the user asks about note connectivity, orphaned notes, most important/central notes, community clusters, missing links between related notes, or wants suggestions for reorganizing the vault. Also use for 'what are the most connected notes?', 'which notes are isolated?', 'how should I restructure this folder?', or any vault analytics question."
user-invocable: true
argument-hint: "[analyze|optimize|centrality|orphans|communities|density] [--folder <subfolder>]"
---

# Vault Graph Skill

Analyze the vault's knowledge graph using three Python scripts located in this skill directory. Produces insights about connectivity, missing links, community structure, and actionable folder reorganization suggestions.

## Scripts

All scripts are in the same directory as this SKILL.md:

| Script | Purpose | Key output |
|--------|---------|-----------|
| `build_graph.py` | Parse vault → NetworkX JSON graph | nodes, edges, stats |
| `analyze_graph.py` | Run analytics on graph JSON | centrality, orphans, bridges, communities, tags, density |
| `optimize_structure.py` | Suggest structural improvements | move candidates, missing links, new folders, split candidates |

**Dependencies**: `networkx`, `pyyaml`, `numpy` (install with `pip3 install networkx pyyaml numpy`)

## Where the Fixes Live

These scripts analyze; they do not repair. Three kinds of finding have their own tools in `scripts/vault/` (run from the vault root; `CLAUDE.md` lists them all). Use those tools for the exact list and for the fix, and do not repair these by hand:

| Finding | Exact list | Fix |
|---------|-----------|-----|
| Orphans (no other note links to the note) | `python3 scripts/vault/lint.py --rule orphan` | `python3 scripts/vault/indexes.py fix` gives every note an inbound link from its folder index; add a real link from a related note where one belongs |
| Unindexed notes (the folder's `_Index.md` does not link the note) | `python3 scripts/vault/lint.py --rule unindexed` | `python3 scripts/vault/indexes.py fix` |
| Missing index entries (notes or sub-folder indexes an index does not list) | `python3 scripts/vault/indexes.py check` | `python3 scripts/vault/indexes.py fix` (preview with `--dry-run`) |

`lint.py` resolves links the way the vault does (titles, aliases and paths), so when its orphan count and the `orphans` mode below disagree, report the `lint.py` count. `indexes.py fix` lists the missing notes in a generated "Also in this folder" block and never changes the hand-written part of an index.

**`depends_on` has a consumer.** `python3 scripts/vault/learning_paths.py build` turns the `depends_on` edges into each topic's `Learning Path.md`, an ordered reading path, and lists the cycles it had to break. So when the analysis touches `depends_on` edges:
- Report cycles in `depends_on` as defects. The usual cause is an overview note that lists its own chapter notes in `depends_on`.
- `depends_on` means strict prerequisites and is authoritative; `used_by` must include every note that depends on the note and may also list looser downstream uses. `python3 scripts/vault/lint.py --rule dependency-inverse` reports where the two disagree.
- After adding or removing a `depends_on` entry, or moving a note to another topic, rerun `python3 scripts/vault/learning_paths.py build`.

**Generated notes distort the graph.** `build_graph.py` does not tell generated notes apart: each topic's `Learning Path.md` and the decks in `Flashcards/` link to most notes of a topic. Leave them out of hub, bridge and community findings, and do not count a link from them as evidence that a note is connected.

## Workflow

### Step 1: Determine scope and mode

Parse the user's request to identify:
- **Scope**: entire vault, a specific folder (e.g. `Research/Bayesian Statistics`), or a sub-topic
- **Mode**: analytics (what's the current state?) vs. optimization (what should change?)
- **Focus**: centrality, orphans, communities, density, missing links, or all

### Step 2: Build the graph

```bash
SKILL_DIR="$(dirname "$0")"  # or use absolute path to skill directory
VAULT="/Users/redam94/Coding/Projects/second-brain"

# Full vault
python3 "$SKILL_DIR/build_graph.py" "$VAULT" -o /tmp/vault_graph.json

# Restricted to a subfolder (faster, more focused)
python3 "$SKILL_DIR/build_graph.py" "$VAULT" --folder "Research/Bayesian Statistics" -o /tmp/graph.json
```

`build_graph.py` skips non-vault directories (`node_modules/`, `content/` — the Quartz mirror of the vault —, `public/`, `quartz/`, `scripts/`) and `raw/` source dumps, so the graph contains only real notes. The `--folder` argument restricts which notes are parsed. The graph JSON still resolves cross-folder links when building edges — use `--folder` on `analyze_graph.py` or `optimize_structure.py` to restrict analysis after building the full graph.

**Graph JSON schema**:
```json
{
  "nodes": [{"id": "relative/path.md", "title": "...", "folder": "...", "tags": [...],
              "doc_type": "...", "depends_on": [...], "used_by": [...],
              "out_links": [...], "is_index": false}],
  "edges": [{"source": "path.md", "target": "path.md", "type": "wikilink|depends_on|used_by"}],
  "stats": {"total_notes": N, "total_edges": M, "folders": [...]}
}
```

### Step 3: Run analysis

```bash
SKILL_DIR="/Users/redam94/Coding/Projects/second-brain/.claude/skills/vault-graph"

# All analytics
python3 "$SKILL_DIR/analyze_graph.py" /tmp/vault_graph.json --mode all --top 15

# Specific modes
python3 "$SKILL_DIR/analyze_graph.py" /tmp/vault_graph.json --mode centrality orphans

# Filter to subfolder after building full graph
python3 "$SKILL_DIR/analyze_graph.py" /tmp/vault_graph.json --folder "Research/Bayesian Statistics" --mode communities density
```

**Available modes**:
- `centrality` — PageRank + in/out degree. Most/least connected notes.
- `orphans` — Notes with no incoming or no outgoing links. True orphans = both.
- `bridges` — Betweenness centrality. Notes that connect otherwise separate clusters.
- `communities` — Greedy modularity community detection. Shows which notes naturally cluster together.
- `tags` — Tag co-occurrence and per-tag internal connectivity.
- `density` — Per-folder edge density and cross-folder link matrix.
- `all` — Run all of the above.

### Step 4: Run optimization (structure suggestions)

```bash
python3 "$SKILL_DIR/optimize_structure.py" /tmp/vault_graph.json --folder "Research"
```

**Output categories**:

| Category | What it finds | Action |
|----------|--------------|--------|
| `move_candidates` | Notes more connected to another folder than their own | Propose moving the note |
| `missing_links` | Note pairs that share many common neighbors but aren't linked | Add wikilinks between them |
| `new_folder_suggestions` | Community clusters scattered across multiple folders | Propose creating a new folder |
| `split_candidates` | High-betweenness notes linking to many different topic areas | Propose splitting the note |

Each suggestion includes a `priority` score, `reason`, and `note_ids` for direct action.

### Step 5: Interpret and present results

After running the scripts, interpret the JSON output and present findings to the user:

**For analytics results**:
- Highlight the top 5 most central notes — these are the knowledge hubs
- Flag true orphans as needing attention, confirm them with `python3 scripts/vault/lint.py --rule orphan`, and name `python3 scripts/vault/indexes.py fix` as the fix (see "Where the Fixes Live"). Never propose deleting a note; that is the owner's decision
- Describe the community structure in plain language
- Identify cross-folder link patterns that reveal hidden connections

**For optimization results**:
- Present move candidates grouped by suggested destination folder
- For missing links: show the pair + shared neighbors so the user can verify relevance
- For new folder suggestions: name the suggested folder based on the community's top tags
- For split candidates: explain what topics the note currently bridges

**Result format**: Present a concise summary (bullet points), then offer to take specific actions (add wikilinks, propose moves, create index notes for new communities).

## Example Commands

```bash
SKILL_DIR="/Users/redam94/Coding/Projects/second-brain/.claude/skills/vault-graph"
VAULT="/Users/redam94/Coding/Projects/second-brain"

# Quick full-vault analytics
python3 "$SKILL_DIR/build_graph.py" "$VAULT" | \
  python3 "$SKILL_DIR/analyze_graph.py" - --mode centrality orphans --top 10

# Full optimization pass on Research folder
python3 "$SKILL_DIR/build_graph.py" "$VAULT" -o /tmp/g.json && \
  python3 "$SKILL_DIR/optimize_structure.py" /tmp/g.json --folder Research

# Community analysis on Bayesian Statistics
python3 "$SKILL_DIR/build_graph.py" "$VAULT" -o /tmp/g.json && \
  python3 "$SKILL_DIR/analyze_graph.py" /tmp/g.json \
    --folder "Research/Bayesian Statistics" --mode communities density
```

## Acting on Results

After presenting analysis, ask the user which suggestions to act on. Then:

- **Add missing wikilinks**: Use Edit tool to insert `[[Note Name]]` in relevant sections
- **Move a note**: Use Bash `mv` to move the file, then update `_Index.md` files and the note's `folder` field
- **Create a new folder**: `mkdir` + move relevant notes + create `_Index.md` (named exactly `_Index.md`, in the routing format of `vault-ingest` Step 7)
- **Update indexes**: Re-read and edit relevant `_Index.md` files to reflect changes; never delete an existing entry
- **Link orphans and list unindexed notes**: run `python3 scripts/vault/indexes.py fix` instead of editing indexes entry by entry

Never move or edit anything under a `raw/` folder, `content/` or `public/`.

After any change, run:

```bash
python3 scripts/vault/lint.py --changed --fix
python3 scripts/vault/indexes.py fix
python3 scripts/vault/learning_paths.py build
python3 scripts/vault/lint.py --changed
```

The first applies the safe repairs to the files you touched and reports links a move broke (fix those by hand). The second lists moved or new notes in their folder indexes. The third rebuilds the reading paths, which depend on which topic folder a note is in. The last must report no errors.

Always re-run `build_graph.py` after making structural changes to verify improvements.
