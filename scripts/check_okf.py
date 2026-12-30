#!/usr/bin/env python3
"""Mechanical drift and hygiene checker for the Option-A OKF Knowledge Hub.

Checks:
1. Strict OKF separation (no .rzk.md or .lean files inside okf/).
2. OKF YAML frontmatter presence and required keys (type, title, description).
3. Relative Markdown link resolution inside okf/.
4. Rzk declaration existence for every `rzk_refs` entry (`path::decl`).
5. Lean declaration existence for every `lean_refs` entry (`path::decl`).
6. Lean Palomar hygiene (`sorry` / custom `axiom`) across any mounted Lean
   submodules under external/ (e.g. external/lean-*, external/rzk-lean-*).
7. HTT ledger links against the Hub HEAD pin.
"""

from __future__ import annotations

import pathlib
import re
import sys
from typing import Dict, List, Set, Tuple

import sync_progress
from lean_scan import LEAN_DECL_RE, lean_code, LEAN_AXIOM_RE

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
OKF_ROOT = REPO_ROOT / "okf"
EXTERNAL_ROOT = REPO_ROOT / "external"

REQUIRED_FM_KEYS = ("type", "title", "description")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
RZK_DECL_RE = re.compile(r"^#(?:def|define|postulate)\s+([^\s:(]+)", re.MULTILINE)
LEAN_SORRY_RE = re.compile(r"\bsorry\b")


def parse_frontmatter(text: str) -> Tuple[Dict[str, object], str, List[str]]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, ["missing opening YAML frontmatter delimiter '---'"]

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}, text, ["missing closing YAML frontmatter delimiter '---'"]

    data, errors = parse_fields(lines[1:end_idx])
    body = "\n".join(lines[end_idx + 1 :])
    return data, body, errors


def parse_fields(lines: List[str]) -> Tuple[Dict[str, object], List[str]]:
    errors: List[str] = []
    data: Dict[str, object] = {}
    current_list_key: str | None = None

    for raw in lines:
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- "):
            if current_list_key is None:
                errors.append(f"list item without key in frontmatter: {raw}")
            else:
                val = stripped[2:].strip().strip('"').strip("'")
                lst = data[current_list_key]
                assert isinstance(lst, list)
                lst.append(val)
            continue
        if ":" not in raw:
            errors.append(f"invalid frontmatter line: {raw}")
            continue
        key, rest = raw.split(":", 1)
        key = key.strip()
        val = rest.strip()
        if key in data:
            errors.append(f"duplicate key '{key}'")
        if val == "[]":
            data[key] = []
            current_list_key = None
        elif val == "":
            data[key] = []
            current_list_key = key
        else:
            data[key] = val.strip('"').strip("'")
            current_list_key = None

    return data, errors


def load_document(path: pathlib.Path) -> Tuple[Dict[str, object], str, List[str]]:
    """Large declaration lists can live beside the page in <stem>.refs.yml."""
    data, body, errors = parse_frontmatter(path.read_text(encoding="utf-8"))
    if "refs_file" not in data:
        return data, body, errors

    refs_path = path.with_suffix(".refs.yml")
    if data["refs_file"] != refs_path.name or not refs_path.is_file():
        errors.append(f"refs_file must name the adjacent file '{refs_path.name}'")
        return data, body, errors

    refs, ref_errors = parse_fields(refs_path.read_text(encoding="utf-8").splitlines())
    errors.extend(f"{refs_path.name}: {err}" for err in ref_errors)
    for key in ("rzk_refs", "lean_refs"):
        if key in data:
            errors.append(f"duplicate {key} in frontmatter and {refs_path.name}")
        elif not isinstance(refs.get(key), list):
            errors.append(f"{refs_path.name}: missing or invalid {key} list")
        else:
            data[key] = refs[key]
    return data, body, errors


def load_rzk_decls(path: pathlib.Path, cache: Dict[pathlib.Path, Set[str]]) -> Set[str]:
    if path not in cache:
        content = path.read_text(encoding="utf-8", errors="replace")
        cache[path] = set(RZK_DECL_RE.findall(content))
    return cache[path]


def load_lean_decls(path: pathlib.Path, cache: Dict[pathlib.Path, Set[str]]) -> Set[str]:
    if path not in cache:
        content = lean_code(path.read_text(encoding="utf-8", errors="replace"))
        cache[path] = set(LEAN_DECL_RE.findall(content))
    return cache[path]


def check_dashboard_pins() -> List[str]:
    pin = sync_progress.hub_pins().get("higher-topos-theory")
    errors = []
    for path in (sync_progress.OUT, sync_progress.README):
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        if path == sync_progress.README:
            start, end = sync_progress.README_START, sync_progress.README_END
            if text.count(start) == text.count(end) == 1 and text.index(start) < text.index(end):
                text = text.partition(start)[2].partition(end)[0]
            else:
                text = ""
        for ledger in (sync_progress.LEDGER, sync_progress.SCOPE):
            pattern = rf"higher-topos-theory/blob/([^/\s]+)/{re.escape(ledger)}\)"
            if not pin or set(re.findall(pattern, text)) != {pin}:
                errors.append(f"{path.name}: missing or stale HTT {ledger} link for Hub HEAD ({pin}). "
                              "Run python scripts/sync_progress.py")
    return errors


def main() -> int:
    errors: List[str] = []
    checked_okf = 0
    checked_rzk_refs = 0
    checked_lean_refs = 0
    checked_links = 0

    if not OKF_ROOT.is_dir():
        print(f"ERROR: OKF directory missing: {OKF_ROOT}", file=sys.stderr)
        return 1

    errors.extend(check_dashboard_pins())

    # 1. Enforce strict OKF separation
    for bad in list(OKF_ROOT.rglob("*.rzk.md")) + list(OKF_ROOT.rglob("*.lean")):
        errors.append(f"OKF separation violation: source file found inside okf/: {bad}")

    rzk_cache: Dict[pathlib.Path, Set[str]] = {}
    lean_cache: Dict[pathlib.Path, Set[str]] = {}

    # 2-5. Inspect all OKF Markdown documents
    for md_path in sorted(OKF_ROOT.rglob("*.md")):
        checked_okf += 1
        rel_md = md_path.relative_to(REPO_ROOT).as_posix()
        fm, body, fm_errors = load_document(md_path)
        for err in fm_errors:
            errors.append(f"{rel_md}: {err}")

        for req in REQUIRED_FM_KEYS:
            if req not in fm or not fm[req]:
                errors.append(f"{rel_md}: missing required OKF frontmatter key '{req}'")

        # Check relative Markdown links inside body
        for target in LINK_RE.findall(body):
            target = target.strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            checked_links += 1
            resolved = (md_path.parent / target_path).resolve()
            if not resolved.exists():
                errors.append(f"{rel_md}: broken relative link -> '{target}'")

        # Check rzk_refs
        rzk_refs = fm.get("rzk_refs", [])
        if isinstance(rzk_refs, list):
            for ref in rzk_refs:
                if "::" not in ref:
                    errors.append(f"{rel_md}: malformed rzk_ref (expected path::decl): {ref}")
                    continue
                ref_file, decl = ref.split("::", 1)
                checked_rzk_refs += 1
                full = (REPO_ROOT / ref_file).resolve()
                if not full.is_file():
                    errors.append(f"{rel_md}: missing Rzk file for rzk_ref '{ref}'")
                    continue
                if decl not in load_rzk_decls(full, rzk_cache):
                    errors.append(f"{rel_md}: Rzk declaration '{decl}' not found in '{ref_file}'")

        # Check lean_refs
        lean_refs = fm.get("lean_refs", [])
        if isinstance(lean_refs, list):
            for ref in lean_refs:
                if "::" not in ref:
                    errors.append(f"{rel_md}: malformed lean_ref (expected path::decl): {ref}")
                    continue
                ref_file, decl = ref.split("::", 1)
                checked_lean_refs += 1
                full = (REPO_ROOT / ref_file).resolve()
                if not full.is_file():
                    errors.append(f"{rel_md}: missing Lean file for lean_ref '{ref}'")
                    continue
                if decl not in load_lean_decls(full, lean_cache):
                    errors.append(f"{rel_md}: Lean declaration '{decl}' not found in '{ref_file}'")

    # 6. Check Palomar hygiene on any mounted Org Lean submodules under external/
    checked_lean_files = 0
    if EXTERNAL_ROOT.is_dir():
        for sub in sorted(EXTERNAL_ROOT.iterdir()):
            if not sub.is_dir():
                continue
            if not (
                sub.name.startswith("lean-")
                or sub.name.startswith("rzk-lean-")
                or (sub / "lean-toolchain").is_file()
            ):
                continue
            for lean_path in sorted(sub.rglob("*.lean")):
                if ".lake" in lean_path.parts:
                    continue
                checked_lean_files += 1
                rel_lean = lean_path.relative_to(REPO_ROOT).as_posix()
                stripped = lean_code(lean_path.read_text(encoding="utf-8"))
                if LEAN_SORRY_RE.search(stripped):
                    errors.append(f"{rel_lean}: contains 'sorry' (violates Palomar hygiene)")
                for ax in LEAN_AXIOM_RE.findall(stripped):
                    errors.append(f"{rel_lean}: contains custom axiom '{ax}' (violates Palomar hygiene)")

    if errors:
        print(f"OKF DRIFT CHECK FAILED ({len(errors)} issue(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        "OKF DRIFT CHECK PASSED: "
        f"{checked_okf} OKF docs, {checked_links} links, "
        f"{checked_rzk_refs} Rzk refs, {checked_lean_refs} Lean refs, "
        f"{checked_lean_files} mounted Lean files (0 sorry, 0 custom axioms)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
