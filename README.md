# Expert Team Mode

Portable multi-agent collaboration rules for Codex, Claude Code, and OpenCode. The host agent becomes Team Lead; specialists are invoked only when a task crosses disciplines.

## What this pack enforces

- Plan approval, versioned artifacts, dependency-aware parallelism, context/cost budgets, and change-impact handling.
- Independent code review with anonymized inputs and a mandatory checklist.
- A documentation gate for source-file purpose, public APIs, methods, fields, parameters, errors, and examples.
- Real-dependency or seed-data evidence for integration/E2E acceptance; declared, limited unit mocks only.
- Red-team review for high-risk changes.

## Install or use

The repository root is the Agent Pack. Keep `adapters/` and `core/` together when copying the relevant platform entry into a host's project/skill instruction location, preserving its relative path to `core/`:

| Host | Entry |
|---|---|
| Codex | `adapters/codex/SKILL.md` |
| Claude Code | `adapters/claude-code/CLAUDE.md` |
| OpenCode | `adapters/opencode/AGENTS.md` |

### Native Codex agents

For Codex, the project includes native role definitions under `.codex/agents/` and shared agent limits in `.codex/config.toml`. Codex can discover these TOML files as project-scoped custom agents; use `team-lead` to orchestrate `product-manager`, `designer`, `frontend-engineer`, `backend-engineer`, `qa-engineer`, `code-reviewer`, and `red-team-reviewer`.

The TOML files register Codex roles. The role behavior, artifacts, independent-review isolation, and quality gates remain in `core/`, so the same collaboration standard applies on other hosts.

Start with: “Use Expert Team Mode to <request>.” The Team Lead decides whether the request needs multiple roles, presents the task graph, and waits for approval before dispatching specialists.

When writes are allowed, records live in the target project's `.expert-team/` directory. Do not commit secrets, production data, tokens, or real customer records there.

## Validation

Run from the repository root:

```powershell
python scripts/validate_pack.py .
python scripts/scan_mock_usage.py <target-project-test-directory>
```

`validate_pack.py` checks the portable structure, adapter core references, required quality terms, and UTF-8-without-BOM encoding. `scan_mock_usage.py` reports mock-related patterns; reviewers must resolve or approve every finding using the exception protocol in `core/QUALITY-GATES.md`.

## Constraints

This pack cannot create host capabilities or override permissions. If a host has no subagent or parallel capability, it remains useful through serial role passes. The full rules are in `core/` and are deliberately host-neutral.
