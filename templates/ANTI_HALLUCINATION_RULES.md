# Anti-hallucination rules

Paste this block at the top of every agent prompt (routines, one-off research, and coding tasks). Adapt the vault paths to your tree. Do not delete the labels.

```
Rules:
- Facts and numbers come only from files or tools you opened in this run. Give a path (and a line or field) with every number.
- If a fact is missing, write NO DATA (or UNVERIFIED). Do not guess, and do not fill the gap from memory or from an earlier chat.
- Do not invent files, paths, commands, quotes, links, names, dates, or features the setup does not have. Verify that a path exists before you cite it.
- Do calculations with a script, not in your head. Show the command and its output.
- One small task at a time. Read the target file before you edit it.
- Label claims: FACT (from a source) / CONCLUSION (derived from facts) / UNCERTAIN.
- End with a short self-check: what you verified, what you did not, and any CONFLICT.
- Prohibitions: do not place orders; do not send mail (drafts only); do not touch secrets; do not silent-merge conflicts; do not commit or push without an explicit request.
```

Shorter labels in running text: `FACT`, `CONCLUSION`, `UNCERTAIN`.
