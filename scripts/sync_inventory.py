#!/usr/bin/env python3
"""Auto-generate a machine-searchable declaration inventory for all mounted external/ repos.

Keeps hand-written OKF Blueprint files minimal (capstone theorems & model/hypothesis
tables only) by mechanically indexing every `.rzk.md` and `.lean` declaration into:
  - okf/generated/inventory.json
  - okf/generated/index.md
"""

from __future__ import annotations

import datetime as dt
import json
import pathlib
import re
from typing import Any, Dict, List

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
EXTERNAL_ROOT = REPO_ROOT / "external"
OUT_DIR = REPO_ROOT / "okf" / "generated"

RZK_DECL_RE = re.compile(r"^#(?:def|define|postulate)\s+([^\s:(]+)", re.MULTILINE)
LEAN_DECL_RE = re.compile(
    r"^(?:(?:private|protected|noncomputable|partial|unsafe|scoped|local)\s+)*"
    r"(?:def|theorem|lemma|structure|inductive|abbrev|class|opaque|axiom)\s+([A-Za-z0-9_'.]+)",
    re.MULTILINE,
)


def strip_lean_comments(text: str) -> str:
    text = re.sub(r"/-.*?-/", "", text, flags=re.DOTALL)
    text = re.sub(r"--.*", "", text)
    return text


def first_md_heading(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def scan_repo(repo_dir: pathlib.Path) -> Dict[str, Any]:
    rzk_files: List[Dict[str, Any]] = []
    lean_files: List[Dict[str, Any]] = []
    rzk_decl_count = 0
    lean_decl_count = 0

    for p in sorted(repo_dir.rglob("*.rzk.md")):
        if any(part in p.parts for part in (".git", "dependencies", "node_modules")):
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        decls = RZK_DECL_RE.findall(text)
        rzk_decl_count += len(decls)
        rzk_files.append(
            {
                "path": p.relative_to(REPO_ROOT).as_posix(),
                "title": first_md_heading(text),
                "decls": decls,
            }
        )

    for p in sorted(repo_dir.rglob("*.lean")):
        if any(part in p.parts for part in (".git", ".lake", "node_modules")):
            continue
        text = strip_lean_comments(p.read_text(encoding="utf-8", errors="replace"))
        decls = LEAN_DECL_RE.findall(text)
        lean_decl_count += len(decls)
        lean_files.append(
            {
                "path": p.relative_to(REPO_ROOT).as_posix(),
                "decls": decls,
            }
        )

    return {
        "name": repo_dir.name,
        "rzk_file_count": len(rzk_files),
        "rzk_decl_count": rzk_decl_count,
        "lean_file_count": len(lean_files),
        "lean_decl_count": lean_decl_count,
        "rzk_files": rzk_files,
        "lean_files": lean_files,
    }


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    repos: List[Dict[str, Any]] = []
    if EXTERNAL_ROOT.is_dir():
        for sub in sorted(EXTERNAL_ROOT.iterdir()):
            if sub.is_dir():
                repos.append(scan_repo(sub))

    today = dt.date.today().isoformat()
    payload = {
        "generated_by": "scripts/sync_inventory.py",
        "repos": repos,
    }

    json_path = OUT_DIR / "inventory.json"
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    lines = [
        "---",
        "type: generated-index",
        "title: Auto-Generated Submodule Declaration Inventory",
        "description: Mechanically extracted file and declaration counts across all mounted external/ submodules; full declaration lookup lives in inventory.json so hand-written OKF blueprints stay minimal.",
        "tags:",
        "  - generated",
        "  - inventory",
        f'updated: "{today}"',
        "---",
        "",
        "# Auto-Generated Declaration Inventory",
        "",
        "Do **not** edit files in `okf/generated/` by hand. Regenerate with:",
        "",
        "```sh",
        "python scripts/sync_inventory.py",
        "```",
        "",
        "Full per-file and per-declaration index for LLM/script lookup: [`inventory.json`](inventory.json).",
        "",
        "| Submodule (`external/`) | `.rzk.md` files | Rzk decls | `.lean` files | Lean decls |",
        "|---|---:|---:|---:|---:|",
    ]
    total_rf = total_rd = total_lf = total_ld = 0
    for r in repos:
        total_rf += r["rzk_file_count"]
        total_rd += r["rzk_decl_count"]
        total_lf += r["lean_file_count"]
        total_ld += r["lean_decl_count"]
        lines.append(
            f"| `{r['name']}` | {r['rzk_file_count']} | {r['rzk_decl_count']} | "
            f"{r['lean_file_count']} | {r['lean_decl_count']} |"
        )
    lines.append(f"| **Total** | **{total_rf}** | **{total_rd}** | **{total_lf}** | **{total_ld}** |")
    lines.append("")

    (OUT_DIR / "index.md").write_text("\n".join(lines), encoding="utf-8")
    print(
        f"INVENTORY SYNCED: {len(repos)} repos, "
        f"{total_rf} Rzk files ({total_rd} decls), "
        f"{total_lf} Lean files ({total_ld} decls) -> okf/generated/"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
