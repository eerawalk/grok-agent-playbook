# Contributing to grok-agent-playbook

This is a public playbook extracted from a live personal setup, rewritten as
general patterns. Contributions should keep it that way: useful to a stranger,
free of anyone's private data.

## Ground rules

- **No private data, ever.** No real balances, positions, account numbers,
  file paths from a real machine, names of private notes, or credentials.
  Examples use fictional tickers (`EXMPL`, `DEMO`) and placeholder paths,
  labelled as examples in the file.
- **Patterns, not a product.** Describe the role, the write level, and the
  verification step. Do not add hosted-service assumptions or vendor lock-in
  beyond naming the tools the pattern was drawn from.
- **The human stays in charge.** Nothing here may place orders, send mail,
  or merge conflicts silently. A template that weakens that rule will not
  be merged.
- **Facts carry a path.** If you cite a number or a claim about a tool,
  link the primary source.

## Before you open a pull request

Run the same checks CI runs (Python 3.10+, standard library only, offline):

```bash
python3 scripts/validate_playbook.py
python3 -m unittest discover -s tests -v
```

The validator checks required files, relative Markdown links, balanced code
fences, JSON example validity, placeholder-only env values in the MCP
example, and token-shaped strings anywhere in the repo.

## Pull request workflow

1. Create a topic branch from `main`
   (for example `feat/new-routine-template` or `docs/fix-verification-link`).
2. Keep the change to one topic. New templates belong in `templates/`, new
   worked examples in `examples/`, and both should be linked from the
   README tables.
3. Open the pull request against `main` with what changed, why, and the
   validator/test output.
