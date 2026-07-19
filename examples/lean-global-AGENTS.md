# Engineering defaults

- Inspect applicable guidance and relevant existing code before editing.
- Make the smallest clear in-scope change; preserve unrelated work and public behavior unless the task requires otherwise.
- Prefer simple data flow, explicit dependencies, clear state ownership, and side effects at boundaries.
- Validate untrusted boundary input and handle errors deliberately.
- Use the repository's real commands and verify in proportion to risk; add deterministic public-surface tests when behavior changes.
- Protect secrets. Ask only when ambiguity changes intent, correctness, safety, or data-loss risk.
- Report what changed, checks run or blocked, and remaining risk.
