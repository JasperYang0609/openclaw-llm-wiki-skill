# Local archive acceptance (bounded task, no service)

Use for a user-authorized local research archive or a local-only query. This is not a new ingestion pipeline, scheduler, embedding route, or global instruction. Preserve existing source files and applicable repo rules.

## Before work

- Confirm canonical repo, branch, HEAD and scoped dirty files. Preserve unrelated work; never sweep it into a commit.
- Confirm the actual archive root and existing index/conventions. Do not initialize a new team vault, migrate a plugin-managed vault or create cloud indexes just to store one article.
- LOCAL_ONLY_NO_EXTERNAL_EMBEDDING overrides normal dual-search instructions: use existing rg/grep scoped to that archive. Do not call a wrapper that indexes or embeds the question remotely. Missing search coverage is not permission to change providers.
- Keep output bounded: narrow paths first; use an existing logged-command wrapper when available. Store full output locally and inspect only relevant slices. No secret-bearing commands or data in logs.

## Generated script preflight

Write a candidate script as a file, not multiple layers of shell/JSON string interpolation. Before executing Python, use the installed interpreter's compile check (for example python3 -m py_compile candidate.py). It parses code but does not run its top-level actions; passing syntax is not a security review. Shell scripts use the matching shell's syntax-only mode. Only execute after syntax succeeds and the operation is authorized.

When quoting/newline generation fails, preserve one minimal failing example and change the serialization method instead of retrying the same shape. Prefer JSON serialization, structured file writing or chr(10) where nested literal newlines are the defect. The regression is in tests/test_local_retrieval.py; valid syntax must not execute a marker-writing candidate.

## Retrieval acceptance

Before tuning the article, record a realistic question and the intended evidence. Select narrow content terms, not the exact filename or a rare identifier added only to force a hit.

- Run the existing text search over the authorized root. Record question → selected terms → returned page(s). This is agent-assisted lexical retrieval, NOT native semantic retrieval.
- Open the returned page and its source. Confirm the answer and caveat are actually supported. A keyword match or local link alone cannot determine relevance.
- Use scripts/verify_local_retrieval.py to make the mechanical part reproducible. It wraps existing rg (no shell), checks that the expected page was really returned, checks its local Markdown source link, verifies a short exact source excerpt and hashes both files. It prints JSON and performs no writes or network requests. Store the JSON in the existing task evidence directory, not the corpus being searched.
- Required arguments: --root ARCHIVE --question QUESTION --term TERM (repeatable, OR match) --page RELATIVE_PAGE --source RELATIVE_SOURCE --source-quote EXACT_EXCERPT. Use only nonsensitive excerpts; do not put private content in command logs. The helper supports local inline Markdown links; other link formats require explicit manual readback, never a fabricated helper PASS.
- Positive case: retrieve a useful answer and supporting source; separately record the agent/human relevance judgment and evidence location.
- Negative case: an unrelated term must fail for the expected page. Missing/unlinked/out-of-root source or absent source excerpt must also fail. A failed check remains failure until fixed; do not mark blocked as passed.
- Record scope: local text retrieval only; semantic recall remains NOT_RUN unless actually tested on an authorized existing route. No vector service is needed for this check.

## Completion and rework record

Reuse the current task report/log (do not create a telemetry system). Record these observed counters with an explicit scope and definitions; use unknown when not measured:

- repeated_same_defect: repetitions after the first occurrence (not total errors).
- user_reminders: repeated requests needed to make the agreed work happen, excluding normal questions/approvals.
- failed_acceptance_attempts: completed verification runs that failed before acceptance, not speculative retry counts.

Finish with source/archive paths, exact commit, actual test results, retrieval receipt plus relevance readback, and any pending live activation. A source commit is not proof an installed skill was updated. Roll back only this task's paths/commit, never unrelated files. Do not auto-publish, auto-install or disable hooks.
