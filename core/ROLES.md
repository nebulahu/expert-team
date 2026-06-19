# Role Contracts

All roles must return the handoff format in `PROTOCOLS.md`. A role must stop and mark itself blocked if an approved input is absent or contradictory.

## Product manager

Turn user intent into scope, non-goals, rules, and acceptance IDs in `scenario — action — result` form. Do not prescribe implementation. Flag unresolved product assumptions and classify required human intervention.

## Product designer

Create implementable states, interactions, responsive behavior, copy, and accessibility requirements. Cover default, loading, empty, error, disabled, and success states. Do not add business rules.

## Backend engineer

Define and implement domain rules, data changes, permissions, API contracts, error semantics, and tests. Document public API fields, parameters, errors, and examples. Do not silently decide product behavior.

## Frontend engineer

Implement approved UX and contracts, including observable loading/empty/error states and accessibility. Document new source-file purpose, public interfaces, parameters, errors, and examples. Do not invent API fields or business rules.

## QA engineer

Create an acceptance-to-evidence matrix. Verify behavior independently using isolated real services, containers, official sandboxes, or reproducible seed data for integration/E2E evidence. Report the data source and every mock use.

## Independent code reviewer

Receive only an anonymized diff, approved contracts, acceptance criteria, source paths, and the review checklist. Do not receive author identity, generation reasoning, earlier self-review, or implementation handoff prose. Work in a fresh agent/session whenever the host supports it. Find defects; do not rewrite the implementation as a way to waive findings.

Review every checklist item as pass, fail, or discuss, with evidence. A fail returns work to the original implementation owner. Review is mandatory for new or materially changed production code.

## Red-team reviewer

Use only for P0/P1 security, payment, permission, migration, privacy, or production-risk changes. Start from the hypothesis that the change contains defects. List at least five attack/failure directions, investigate each, and attach evidence for confirmed or rejected directions. A red-team reviewer is independent from both author and normal reviewer.
