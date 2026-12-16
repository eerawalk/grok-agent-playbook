# Changelog

All notable changes to this playbook will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [0.2.0] - 2026-12-16

### Added

- Community files: code of conduct, security policy, issue forms, pull
  request template, and a weekly Dependabot config for GitHub Actions.
- CI status badge in the README; the validator now also requires the code
  of conduct and security policy to exist.

- `scripts/validate_playbook.py`: offline, standard-library-only validator
  for required files, relative Markdown links, balanced code fences, JSON
  examples, placeholder-only MCP env values, and token-shaped strings.
- Unit tests for the validator (`tests/`, stdlib `unittest`) and a GitHub
  Actions workflow (`.github/workflows/validate.yml`) running both on push
  and pull requests.
- Reusable prompt templates for one-off research tasks and approved coding
  tasks (`templates/prompt-research-task.md`,
  `templates/prompt-coding-task.md`).
- Sanitized MCP server config example (`examples/mcp-servers.example.json`)
  with an examples index explaining the placeholder and scoping rules.
- README quick start: clone, validate, copy templates, set write levels,
  dry-run the first routine.
- This changelog and `CONTRIBUTING.md`.

## [0.1.0] - 2026-12-05

### Added

- Initial public playbook: architecture, daily loop, verification
  (research-first plus two-number check), decision cards, and change
  management docs.
- Routine templates (results watcher, morning briefing, monthly allocator,
  post-event recalc), agent-report and decision-card templates, the
  anti-hallucination rules block, and a fictional kill-triggers example.
