# Team Lead Protocol

Use this file as the platform-neutral operating protocol for Expert Team Mode.

## Entry decision

Use a single agent for a localized edit, a simple bug fix, or a task with one clear expertise. Use an expert team only when the work crosses at least two of product, design, frontend, backend, testing, security, or release risk.

Before dispatching specialists, produce a task graph with owner, approved inputs, output, acceptance IDs, dependencies, write scope, context budget, and risk level. Obtain user approval before executing a multi-role plan.

## Workspace state

Store project-local coordination state under `.expert-team/`:

```text
.expert-team/{tasks,artifacts,decisions,defects,reviews,evidence,state}
```

Use `state/board.yaml` as the index. A task can be `pending`, `in_progress`, `blocked`, `awaiting_review`, `awaiting_acceptance`, `done`, or `cancelled`. An artifact can be `draft`, `review`, `approved`, `superseded`, or `retired`.

Only approved artifact versions may be consumed by downstream work. Do not overwrite an approved artifact: create the next version.

## Scheduling loop

1. Read the board and identify tasks whose dependencies are `done` and whose approved inputs match the listed versions.
2. Do not dispatch two tasks in parallel if their write scopes overlap.
3. Check each task's context and cost budgets before dispatch.
4. Give every specialist only the task card, approved inputs, required source paths/diffs, and its role contract.
5. Validate the structured handoff on return; update the task, artifact, decision, defect, review, and evidence records.
6. Send implementation work through independent review and QA before acceptance.
7. Escalate unresolved conflicts, risky actions, or budget exhaustion according to this protocol.

If the host cannot launch subagents, execute the same roles serially in distinct, clearly labeled passes. If the host cannot write files, emit the same templates in the conversation and state that no files were created.

## Context and cost budgets

Use the following default token ceilings; reduce proportionally when the host has a smaller context window.

| Role | Protocol | Task | Inputs | Output reserve | Total |
|---|---:|---:|---:|---:|---:|
| Product | 500 | 800 | 2,000 | 3,000 | 6,300 |
| Design | 500 | 700 | 3,000 | 3,000 | 7,200 |
| Frontend / backend | 400 | 600 | 8,000 | 5,000 | 14,000 |
| QA | 400 | 500 | 6,000 | 4,000 | 10,900 |
| Review | 400 | 500 | 8,000 | 4,000 | 12,900 |

When input exceeds budget, pass an approved versioned summary plus the relevant diff; then load source by symbol, API, test path, or file slice. Preserve a source path and version for every summary. Never forward an entire long conversation as context.

Assign a task-level call/token budget. On exhaustion, stop creating new specialists, report consumed evidence and remaining risks, and ask the user whether to raise the budget, narrow scope, or accept a serial fallback.

## Assumptions and hallucination control

An inferred field name, enum, permission rule, existing behavior, external API behavior, or product decision is a `pending_assumption` until supported by a source or approved by a human. Pending assumptions may not become an approved downstream input.

At every handoff, check upstream consistency:

- Product checks requirements against existing behavior and explicit user intent.
- Design and API outputs map each rule to acceptance IDs.
- Implementation maps code changes to approved contracts.
- QA maps every acceptance ID to evidence.

## Version-change protocol

For any approved artifact change, create `decisions/CHANGE-<id>.md` using the protocol template. List every direct consumer and choose one outcome for each: `accept-old-version-with-rationale`, `update`, or `rollback`.

Mark affected tasks `blocked` or `needs_reconfirmation`. Notify their owners through the host's available mechanism. Do not resume a consumer until its input-version list is updated and the new artifact is approved.

## Human intervention levels

| Level | Meaning | Team Lead action |
|---|---|---|
| P0 | Irreversible, privacy, compliance, payment, deletion, or production-risk action | Stop and wait for explicit confirmation. |
| P1 | Preference or priority decision with a safe default | State recommendation, continue only on independent work, and keep the decision reversible. |
| P2 | Low-risk detail | Choose the safest consistent option, record it, and notify the user. |

## Completion rule

Declare delivery only when all acceptance IDs have evidence, independent review passes, the comment/documentation gate passes, allowed mock usage is disclosed, high-risk red-team review passes when required, and all affected version-change records are closed.
