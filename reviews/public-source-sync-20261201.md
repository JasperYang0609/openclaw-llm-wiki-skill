# Public source synchronization delta — 2026-12-01

Baseline: main `2d6fbf01f244a5ceec0935508cd9fc37f463acbb` and existing security/smoke tests. Scope is the reusable local-only lexical retrieval acceptance helper, reference, related Skill/prompt corrections and synthetic regression tests. The implementation was ported selectively; internal operational/archive reports are not published. No vault, production index, installed Skill, scheduler or embedding setting is modified.

Affected controls: A01 path/symlink containment; A05 fixed-string argv search without a shell or rg config; A08 real search hit plus exact source linkage/hash (not semantic relevance); A10 empty input, missing evidence/search tool and no-hit fail closed. Untrusted documents remain data. Local-only search never calls an embedding provider; approved production remains Gemini without fallback.

Verification: 57 repository tests pass, including traversal/symlink rejection, literal regex/options, missing/unlinked source, wrong quote, no-hit, error-output privacy, compile-without-execution and instruction payload regressions. Public-content scan and diff checks run before publication. Existing initialization/migration governance is retained rather than overwritten by an older installed copy.

Rollback: normal Git revert of the synchronization commit. Source publication does not claim installed activation.
