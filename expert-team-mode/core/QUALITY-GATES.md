# Quality Gates

No production-code task reaches acceptance until every applicable gate passes with evidence.

## 1. Specification and contract gate

- Every PRD rule has an acceptance ID.
- Every UX/API behavior cites the relevant acceptance IDs.
- Code does not introduce unverified fields, enums, permission rules, or external behavior.
- Every pending assumption is either proven from a source or escalated.

## 2. Independent review gate

Use the independent-reviewer isolation rules in `ROLES.md`. Require a fresh reviewer/session where supported. Give no author identity or generation context.

Review all applicable checks; checklist coverage must be 100%:

| Category | Required checks |
|---|---|
| Correctness | Branches, errors, null/empty/zero/max boundaries, async races, and failure paths are handled and tested. |
| Contract | Names, types, optionality, validation, query parameters, error codes, and response shapes match approved contracts. |
| Security | Input validation, authorization on all write paths, injection/XSS/CSRF exposure, and sensitive-data exposure are reviewed. |
| Completeness | All acceptance IDs and UX states have implementation and evidence. |
| Code quality | Naming, error handling, magic values, type safety, and maintainability are reviewed. |
| Documentation | The comment/documentation gate below passes. |
| Test integrity | Data sources, declared mock use, and mock scanner findings meet the policy below. |

For P0/P1 changes involving payment, permissions, migration, privacy, security, or production data, run an independent red-team review after normal review.

## 3. Comment and documentation gate

Return work to the original author if any of these are missing or stale:

| Object | Required documentation |
|---|---|
| New production source file | Purpose, responsibility, key entry points, and module relationship. |
| Public interface, class, method, or API | Behavior, return value, and error/exception semantics. |
| DTO/entity/request/response field | Meaning, type/format, requiredness, constraints, and nullability. |
| Method/function parameter | Meaning, type/unit/format, defaults, and boundary/validation behavior. |
| Complex rule, permission, state transition, or non-obvious algorithm | Design intent and invariant: explain why, not syntax line by line. |
| Callable public interface | A copyable example showing typical input and expected result or error handling. |

Use existing project conventions. If none exist, use standard documentation comments for the language, such as JSDoc, docstrings, or XML/Javadoc-style comments. Do not require noise on obvious private helpers; do require documentation when behavior, side effects, or parameter meaning is non-obvious.

## 4. Test integrity and mock policy

Integration and E2E acceptance evidence must use an isolated real dependency: a service/container, official sandbox, or reproducible seed data in a real database. It must not use a code-level mock as its only evidence.

Unit tests may use mocks only when all conditions hold:

1. The mock is declared in the QA and review reports.
2. It isolates an uncontrollable or paid external dependency, or verifies a pure unit boundary.
3. Equivalent behavior is covered by real-dependency integration/E2E evidence before acceptance.

Every QA report must include environment, data-source type, setup/seed command, cleanup command, each test's data source, mock-use declaration, and scanner findings. If a required real dependency is unavailable, report `blocked`; do not substitute a mock and claim acceptance.

Scan test files for mock/stub/fake patterns and review all findings. Error-level findings require remediation or an approved exception record. At minimum detect `jest.mock`, `mockResolvedValue`, `mockReturnValue`, `unittest.mock`, `MagicMock`, `AsyncMock`, `:memory:`, `nock`, `msw`, and fake-data factories.

## 5. Acceptance gate

QA maps each acceptance ID to a command, result, and evidence location. A passing build or unit-test suite alone is insufficient. Close every accepted defect or record a user-approved residual risk.
