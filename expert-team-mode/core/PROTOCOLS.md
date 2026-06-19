# Collaboration Protocols

## Task card

```yaml
---
id: FE-01
owner: frontend
status: pending
risk: P1
depends_on: [UX-01, BE-01]
input_versions: [PRD-1.0, UX-1.0, API-1.0]
write_scope: [src/orders/]
acceptance_ids: [AC-01, AC-02]
context_budget: 14000
call_budget: 2
---
Goal: Implement order filters without changing authorization.
Output: source changes, tests, implementation report.
```

## Specialist handoff

```markdown
## Task result: FE-01

- Status: done / blocked / needs_decision
- Approved inputs used: PRD-1.0, UX-1.0, API-1.0
- Source evidence: `path:line` or artifact version
- Completed work:
  - ...
- Artifacts and changed files:
  - ...
- Verification:
  - Command: `...`
  - Result: pass / fail / blocked
  - Data source: real service / container / official sandbox / seed data / unit mock
  - Mock use: none / declared list and rationale
- Pending assumptions or risks:
  - ...
- Next consumer and required checks:
  - ...
```

## Review report

```markdown
## Independent review: FE-01

| Check | Result | Evidence |
|---|---|---|
| Correctness | pass / fail / discuss | ... |
| Contract consistency | pass / fail / discuss | ... |
| Security | pass / fail / discuss | ... |
| Acceptance completeness | pass / fail / discuss | ... |
| Comment and documentation gate | pass / fail / discuss | ... |
| Mock policy | pass / fail / discuss | ... |

- Checklist coverage: N/N (must be 100%)
- Required fixes:
  - `path:line` — issue and expected correction
- Verdict: pass / return_to_author
```

## Change impact record

```markdown
## CHANGE-001

- Changed artifact: PRD-1.0 → PRD-1.1
- Change: ...
- Consumers:
  - UX-01: update / owner / notification status
  - FE-01: rollback / owner / notification status
- Team Lead decision: ...
- Closure evidence: ...
```

## Defect report

```markdown
## DEFECT-001

- Environment and data source: ...
- Preconditions: ...
- Steps to reproduce: ...
- Expected: ...
- Actual: ...
- Severity: P0 / P1 / P2
- Evidence: command output, screenshot, log, or response
- Owner: ...
```
