# Walkthrough: Order Filters

## Request and Team Lead decision

**Request:** Add order-status and date-range filters to the admin order list, retaining the last applied selection.

The Team Lead chooses expert mode because this crosses product rules, UX, API, frontend behavior, QA, and review. It creates the following approved task graph:

| Task | Owner | Approved input | Dependency | Output |
|---|---|---|---|---|
| PM-01 | Product | user request | — | PRD-1.0 |
| UX-01 | Design | PRD-1.0 | PM-01 | UX-1.0 |
| BE-01 | Backend | PRD-1.0 | PM-01 | API-1.0 + tests |
| FE-01 | Frontend | PRD-1.0, UX-1.0, API-1.0 | UX-01, BE-01 | UI + tests |
| RV-01 | Independent review | anonymized FE/BE diff, contracts | FE-01, BE-01 | review report |
| QA-01 | QA | approved implementation and contracts | RV-01 | evidence matrix |

## PM-01 — PRD-1.0

- **AC-01:** An authorized administrator can apply one or more allowed statuses.
- **AC-02:** A date range rejects an end date earlier than its start date.
- **AC-03:** A refresh restores the last successfully applied filters in the same browser.
- **AC-04:** No matching orders display an explicit empty state.
- **AC-05:** Unauthenticated or unauthorized users cannot read orders.

The retention decision is local browser storage, not cross-device server persistence. That is an approved product decision, not a frontend assumption.

## UX-01 and BE-01 — parallel artifacts

`UX-1.0` defines filter controls plus default, loading, empty, error, disabled, and applied-filter states. `API-1.0` defines:

```text
GET /orders?statuses=paid,shipped&from=2026-01-01&to=2026-01-31
200: paginated order data
400: invalid date range or status enum
401/403: authentication/authorization failure
```

Both artifacts cite `AC-01` through `AC-05`. The Team Lead approves both before unblocking FE-01.

## FE-01 — implementation handoff

The frontend author receives only `PRD-1.0`, `UX-1.0`, and `API-1.0`. The change includes a documented `OrderFilter` module, public filter-model field definitions, parameter/return/error documentation for public helpers, and a consumer example.

The author reports a pending assumption: date values use local calendar dates. The Team Lead asks backend/product to confirm it before final acceptance rather than allowing a silent timezone interpretation.

## RV-01 — independent review

The reviewer receives an anonymized diff, the contracts, acceptance IDs, and `QUALITY-GATES.md`; it does not receive the frontend author's conversation or rationale. The reviewer checks contract names, 400/401/403 paths, empty/loading/error UI, access control, documentation, and test integrity.

If the reviewer finds a missing `from` parameter boundary description or an undocumented DTO field, it returns FE-01 to the original author. It does not patch the defect and waive the gate.

## QA-01 — seed-data evidence

QA starts an isolated real database/service container and uses `scripts/seed-test-data.ts` and `scripts/cleanup-test-data.ts` supplied by the target project. Its report records:

| Acceptance ID | Test | Data source | Result |
|---|---|---|---|
| AC-01 | multi-status query | seed data: pending/paid/shipped/cancelled | pass |
| AC-02 | inverted dates | real API request, no fixture | pass |
| AC-03 | reload filters | seeded account + browser storage | pass |
| AC-04 | no-match query | real empty result | pass |
| AC-05 | no token / foreign account | real authorization middleware | pass |

QA explicitly records `Mock use: none for integration/E2E acceptance`. Any unit mock is separately declared and cannot substitute for this evidence.

## Midstream change — PRD-1.1

The requester adds: “Store at most three saved filter combinations.” The Team Lead creates `CHANGE-001`:

```text
PRD-1.0 → PRD-1.1
UX-01: update with limit feedback
BE-01: accept old version with rationale; persistence is client-side
FE-01: update validation and storage behavior
QA-01: reconfirm AC-03 evidence
```

FE-01 and QA-01 are blocked until `PRD-1.1` and the updated UX artifact are approved. The final delivery occurs only after new evidence, independent review, comment gate, and change-impact closure all pass.
