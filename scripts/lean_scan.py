"""Shared lexical scan for the Hub's Lean declaration inventory and reference checks."""

import re

PREFIX = r"^[ \t]*(?:(?:@\[[^\]\n]*\]|private|protected|noncomputable|partial|unsafe|scoped|local)[ \t]+)*"
IDENT = r"((?:«[^»\n]+»|[\w'\u0300-\u036f\u2070-\u209f!?]+)(?:\.(?:«[^»\n]+»|[\w'\u0300-\u036f\u2070-\u209f!?]+))*)"
LEAN_DECL_RE = re.compile(PREFIX + r"(?:def|theorem|lemma|structure|inductive|abbrev|class|opaque|axiom)\s+" + IDENT, re.M)
LEAN_AXIOM_RE = re.compile(PREFIX + r"axiom\s+" + IDENT, re.M)

# Consume quotes before looking for comment delimiters inside them.
TOKEN = re.compile(r"""«[^»\n]*»|--[^\n]*|/-|\br(?P<hash>#*)"|"(?:\\.|[^"\\])*"|(?<![\w'])'(?:\\.|[^\\'\n])'""", re.S)
COMMENT_DELIMITER = re.compile(r"/-|-/")

def lean_code(text: str) -> str:
    """Mask literals and nested comments, keeping line and token boundaries."""
    parts = []
    pos = 0
    while match := TOKEN.search(text, pos):
        parts.append(text[pos:match.start()])
        end = match.end()
        if match.group().startswith("«"):
            parts.append(match.group())
            pos = end
            continue
        if match.group() == "/-":
            depth = 1
            for delimiter in COMMENT_DELIMITER.finditer(text, end):
                depth += 1 if delimiter.group() == "/-" else -1
                if not depth:
                    end = delimiter.end()
                    break
            else:
                end = len(text)
        elif match.group("hash") is not None:
            close = '"' + match.group("hash")
            offset = text.find(close, end)
            end = len(text) if offset < 0 else offset + len(close)
        parts.append(re.sub(r"[^\n]", " ", text[match.start():end]))
        pos = end
    return "".join(parts) + text[pos:]
