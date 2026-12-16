# Security Policy

## Supported versions

The latest release of the playbook (templates, examples, and the validator
script) is supported. Older snapshots are not patched; re-copy the current
templates instead.

## Reporting a problem

This repository contains documentation, templates, sanitized examples, and
one offline validation script. It holds no credentials and runs no service.

If you find a real credential, private data, or a template/example that
would lead a user to leak secrets or grant an agent wider access than the
write levels intend, report it privately through GitHub's private
vulnerability reporting:

https://github.com/eerawalk/grok-agent-playbook/security/advisories/new

Do not open a public issue containing a real token or private data. If a
credential was ever committed anywhere, treat it as compromised and rotate
it first; removing it from history is not enough.

The validator (`scripts/validate_playbook.py`) fails on token-shaped
strings and on non-placeholder env values in the MCP example, and CI runs
it on every pull request. A bypass of those checks is in scope for a
private report.
