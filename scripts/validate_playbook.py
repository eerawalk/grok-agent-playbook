#!/usr/bin/env python3
"""Validate the playbook: links, code fences, JSON examples, secret shapes.

Standard library only, no network. Run from anywhere:

    python3 scripts/validate_playbook.py [repo-root]

Exit code 0 means every check passed; 1 prints one line per problem.
The same checks run in CI (.github/workflows/validate.yml).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

REQUIRED_FILES = [
    "README.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "LICENSE",
    "docs/architecture.md",
    "docs/change-management.md",
    "docs/daily-loop.md",
    "docs/decision-cards.md",
    "docs/verification.md",
    "templates/ANTI_HALLUCINATION_RULES.md",
    "templates/agent-report.md",
    "templates/decision-card.md",
    "templates/kill_triggers.example.json",
    "templates/prompt-coding-task.md",
    "templates/prompt-research-task.md",
    "templates/routine-monthly-allocator.md",
    "templates/routine-morning-briefing.md",
    "templates/routine-post-event-recalc.md",
    "templates/routine-results-watcher.md",
    "examples/README.md",
    "examples/mcp-servers.example.json",
    "scripts/validate_playbook.py",
]

# Shapes that must never land in a public playbook. Deliberately specific so
# prose about secrets ("do not touch secrets") does not trip the check.
SECRET_PATTERNS = [
    ("GitHub fine-grained token", re.compile(r"github_pat_[A-Za-z0-9_]{20,}")),
    ("GitHub classic token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("OpenAI-style key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("AWS access key id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv"}


def iter_files(root: Path, suffixes: tuple[str, ...]) -> list[Path]:
    out = []
    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix in suffixes:
            out.append(path)
    return out


def check_required(root: Path) -> list[str]:
    return [
        f"missing required file: {name}"
        for name in REQUIRED_FILES
        if not (root / name).is_file()
    ]


def check_markdown(root: Path) -> tuple[list[str], int, int]:
    """Balanced code fences and resolvable relative links."""
    problems: list[str] = []
    md_files = iter_files(root, (".md",))
    link_count = 0
    for path in md_files:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(root)
        fences = sum(
            1 for line in text.splitlines() if line.lstrip().startswith("```")
        )
        if fences % 2:
            problems.append(f"{rel}: unbalanced code fences ({fences})")
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            link_count += 1
            clean = unquote(target.split("#", 1)[0])
            if not clean:
                continue
            if not (path.parent / clean).resolve().exists():
                problems.append(f"{rel}: broken relative link -> {target}")
    return problems, len(md_files), link_count


def check_json(root: Path) -> tuple[list[str], int]:
    problems: list[str] = []
    json_files = [
        p
        for p in iter_files(root, (".json",))
        if p.relative_to(root).parts[0] in ("templates", "examples")
    ]
    for path in json_files:
        rel = path.relative_to(root)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            problems.append(f"{rel}: invalid JSON ({exc})")
            continue
        if path.name == "kill_triggers.example.json":
            for key in ("owned", "watchlist"):
                rows = data.get(key)
                if not isinstance(rows, list) or not rows:
                    problems.append(f"{rel}: '{key}' must be a non-empty list")
                    continue
                for row in rows:
                    if not row.get("ticker") or not row.get("kill_trigger"):
                        problems.append(
                            f"{rel}: every {key} row needs ticker + kill_trigger"
                        )
        if path.name == "mcp-servers.example.json":
            problems.extend(check_mcp_example(rel, data))
    return problems, len(json_files)


def check_mcp_example(rel: Path, data: object) -> list[str]:
    """Example MCP config: servers present, env values are placeholders."""
    problems: list[str] = []
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict) or not servers:
        return [f"{rel}: expected a non-empty 'mcpServers' object"]
    for name, cfg in servers.items():
        if not isinstance(cfg, dict) or not cfg.get("command"):
            problems.append(f"{rel}: server '{name}' needs a command")
            continue
        for key, value in (cfg.get("env") or {}).items():
            text = str(value)
            if not (text.startswith("${") or "REPLACE" in text or "example" in text):
                problems.append(
                    f"{rel}: env {key} for '{name}' must be a placeholder, "
                    "not a real value"
                )
    return problems


def check_secrets(root: Path) -> list[str]:
    problems: list[str] = []
    for path in iter_files(root, (".md", ".json", ".yml", ".yaml", ".py", ".txt")):
        if path.name == "validate_playbook.py":
            continue  # this file defines the patterns it searches for
        text = path.read_text(encoding="utf-8", errors="replace")
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(text):
                problems.append(
                    f"{path.relative_to(root)}: looks like a {label}; "
                    "remove it and rotate the credential"
                )
    return problems


def validate(root: Path) -> tuple[list[str], dict[str, int]]:
    problems = check_required(root)
    md_problems, md_count, link_count = check_markdown(root)
    json_problems, json_count = check_json(root)
    problems += md_problems + json_problems + check_secrets(root)
    stats = {
        "markdown_files": md_count,
        "relative_links": link_count,
        "json_examples": json_count,
    }
    return problems, stats


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    root = Path(args[0]).resolve() if args else Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"error: not a directory: {root}", file=sys.stderr)
        return 2
    problems, stats = validate(root)
    if problems:
        print(f"FAIL: {len(problems)} problem(s) in {root}")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print(
        "OK: {markdown_files} markdown files, {relative_links} relative links, "
        "{json_examples} JSON examples, no secret shapes".format(**stats)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
