# Wiki Schema — {{TEAM_NAME}}

> Customer-facing name: **企業智庫 / Enterprise Knowledge Hub**

## Domain

{{DOMAIN_DESCRIPTION}}

## Roles

- **Employee**: query in an authorized channel
- **Boss**: query + review lint reports + sign off on schema changes
- **Consultant admin**: schema design + AI suggestion approval + migrations

Employees do not edit the schema or any vault files directly.

## Conventions

- File names: lowercase, hyphens, no spaces (e.g., `{{TEAM_NAME_SLUG}}-brand-voice.md`)
- Every page starts with YAML frontmatter (all 9 fields required, see below)
- Use `[[wikilinks]]` to link between pages — AI auto-fills at create time, no minimum enforced
- When updating a page, always bump the `updated` date
- Every new page must appear in `index.md` under the correct Layer-2 category
- Log authorized changes in `log.md`; read-only requests do not write files
- Use local Git for authorized writes. Never rerun the initializer against an existing vault.

## Frontmatter (9 fields, ALL required)

```yaml
---
title: Page title in plain language
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: decision | sop | customer | product | contact | person | concept | comparison | synthesis | query | brand | policy | deliverable | meeting | incident | metric | vendor | template | glossary | summary
tags: [from-taxonomy, ...]
sources: [raw/articles/source-file.md, discord/2026-06-25-channel-name.md, ...]
confidence: low | medium | high
wikilinks_confidence: low | medium | high
categories: [primary-folder, optional-secondary-folder]
---
```

Missing any field → page rejected back to `inbox/` for completion.

## Tag taxonomy (mixed strictness)

### Strict tier — must be pre-registered here BEFORE use

Define under {{TEAM_NAME}} below. Examples to seed:

- **Customers**: `customer-acme`, `customer-globex`, ...
- **Products**: `product-line-a`, `product-line-b`, ...
- **Layer-2 types**: `type-decision`, `type-sop`, `type-customer`, ... (one per active folder)

### Loose tier — free-form OK

- Time / period: `2026q1`, `2026-06-25`, `weekly`
- Sentiment / status: `urgent`, `wip`, `done`, `blocked`
- Ad-hoc descriptors: anything else descriptive

<!-- CUSTOMIZE FOR {{TEAM_NAME}} BELOW -->

### Strict-tier customers (add as relationships form)

- (none yet — add as they appear)

### Strict-tier products (add as products are named)

- (none yet — add as they appear)

### Strict-tier Layer-2 types (active for this team)

<!-- Mark which of the 20 categories are active. Folder-on-demand = only enable what the team uses. -->

- [ ] `type-decision` (decisions/)
- [ ] `type-sop` (sops/)
- [ ] `type-customer` (customers/)
- [ ] `type-product` (products/)
- [ ] `type-contact` (contacts/)
- [ ] `type-person` (people/)
- [ ] `type-concept` (concepts/)
- [ ] `type-comparison` (comparisons/)
- [ ] `type-synthesis` (syntheses/)
- [ ] `type-query` (queries/)
- [ ] `type-brand` (brand/)
- [ ] `type-policy` (policies/)
- [ ] `type-deliverable` (deliverables/)
- [ ] `type-meeting` (meetings/)
- [ ] `type-incident` (incidents/)
- [ ] `type-metric` (metrics/)
- [ ] `type-vendor` (vendors/)
- [ ] `type-template` (templates/)
- [ ] `type-glossary` (glossary/)
- [ ] `type-summary` (summaries/)

## Page thresholds

- **Build a page** when even a single source mentions an entity / concept / decision / incident AND AI judges substantive content
  - Substantive = factual statement, named entity, specific decision, commitment, lesson
  - Filtered out = chit-chat, emoji, reactions, acknowledgments, off-topic
  - Mark single-source pages with `single_source: true` for potential lint upgrade
- **Add to existing page** when a new source mentions something already covered
- **Don't build a page** for content that fails the AI substance filter — let it stay in `inbox/` or be discarded
- **Split a page** when it exceeds ~200 lines — break into sub-topics with cross-links
- **Archive a page** when fully superseded — move to `_archive/`, remove from index

## Layer-2 category guide (20 folders)

### Core 10

- `decisions/` — boss/team decisions, judgment basis ("why we picked X")
- `sops/` — standard operating procedures, playbooks
- `customers/` — customer profile, project history per client
- `products/` — product/service specs, knowledge
- `contacts/` — external partners, vendors-as-contacts
- `people/` — internal team, roles, boss/expert views
- `concepts/` — definitions, terminology, frameworks
- `comparisons/` — side-by-side analysis (A vs B)
- `syntheses/` — multi-source consolidated takes
- `queries/` — filed Q&A worth keeping

### Highly recommended 5 (enable if the team will use)

- `brand/` — brand voice, visual guidelines (essential for marketing teams)
- `policies/` — HR policies, org chart, compliance
- `deliverables/` — approved team reports / proposals
- `meetings/` — meeting transcripts, consensus
- `incidents/` — lessons learned, post-mortems

### Nice-to-have 5 (only if needed)

- `metrics/` — KPI definitions, formulas
- `vendors/` — supplier records (deeper than contacts/)
- `templates/` — forms, contract templates
- `glossary/` — industry-specific dictionary
- `summaries/` — one-pager per ingested source (Karpathy v1 per-source digest pattern); enable when the consultant wants explicit source digests separate from classified pages

**Folder-on-demand**: do not pre-create empty folders. Only open what the team actually uses. Re-evaluate at every schema review.

## Update policy (contradictions)

1. Check dates — newer generally supersedes older
2. If genuinely contradictory, keep both positions with dates and sources
3. Mark in frontmatter: `contradictions: [other-page-name]`
4. Flag for review in next lint report

## Search & retrieval

Use scoped, local text search (`rg` or `grep`) and read back the matching page and source. `index.md` is a catalog, not a vector index. `_meta/lancedb-config.yaml` records a possible project name, not a running service or approval to index.

Keep ingestion, semantic search, cross-vault access, external processing and schedules off unless separately authorized. Do not infer permission from a configured key, a local vector store or a successful schema migration.

## Lint configuration

Run on request. Use `--no-log` for read-only checks. The CLI reports checks 11 and 12 as pending; only an authorized agent task can perform them.

Active checks (13):
1. broken wikilinks
2. orphan pages
3. frontmatter missing
4. tag drift (strict tier only)
5. index drift
6. stale pages (>90 days)
7. oversized pages (>200 lines)
8. log rotation (>500 entries)
9. lancedb freshness
10. **應建未建** — multi-source mentions without page
11. **missing cross-refs** — suggest links; modify only in an authorized batch
12. **data gaps** — approved local sources only; NEVER web search
13. **contradictions** — scan `contradictions: [...]` frontmatter for missing targets, one-sided pairings, or unresolved >30 days

Record completed changes only in an authorized write session.

## Privacy and backup

- Do not put secrets, credentials or raw private exports in this vault, Git, prompts or logs.
- Keep a separately verified private local copy including `.git`, metadata and untracked files. Restore to a new location first.
- Export, share or use an external service only after explicit approval of the data, destination and cost.

## Schema evolution governance

1. Confirm admin authority; role labels alone grant no permissions.
2. Preview the impact and verify a clean working tree and separate backup.
3. Obtain approval and two-step confirmation for destructive operations.
4. Verify the scoped local commit and file changes; stop on errors.
5. Report to the requester. Do not notify others or reindex automatically.

## Team-specific overrides for {{TEAM_NAME}}

<!-- Example: File equipment return procedures under sops/ and rule changes under decisions/. -->
