# Strategy — "Ship It in One Shot"

Judge criteria, in order: (1) a reusable prompt formula an AI coding agent can be handed to ship a clean, zero-bug TypeScript app in one shot, (2) concrete engineering constraints, (3) a verification loop with proof, (4) reusability across projects, (5) clarity and economy.

- Reusable from the first words: [APP] and [FEATURE] placeholders make it paste-ready for any project, not tied to one app.
- Concrete constraints, named as non-negotiable: strict mode, no `any`, no `as` casts, no `@ts-ignore`, every function typed, every error a typed Result or an explicit throw, never a silent catch.
- Verification loop with proof: failing test first, then the fix, then the green run log and the exact commands — the agent cannot claim 'shipped' without showing its work.
- Ambiguity handled, not ignored: ask one question and record the assumption in a code comment.
- Economy: every clause is a rule or a check; nothing is filler.
