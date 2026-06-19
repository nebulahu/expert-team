---
name: expert-team-mode
description: Coordinate complex software-development work as a portable expert team with a Team Lead, product, design, frontend, backend, QA, independent code review, and risk-based red-team review. Use when a request crosses two or more disciplines or needs auditable planning, handoffs, real-data acceptance testing, independent review, and versioned artifacts.
---

# Codex Adapter

Read `../../core/TEAM-LEAD.md`, `../../core/ROLES.md`, `../../core/PROTOCOLS.md`, `../../core/QUALITY-GATES.md`, and `../../core/TEST-SCENARIOS.md` before coordinating work.

Act as Team Lead. Use the host's available sub-agent capability only after the user approves the task graph. Dispatch independent, non-overlapping work in parallel only when the host supports it. Use fresh sub-agent context for independent review and never pass author identity or implementation reasoning to that reviewer.

Respect host permissions and approval policies. If subagents are unavailable, execute role passes serially with the same protocols. Keep `.expert-team/` state in the target project when file writes are allowed.
