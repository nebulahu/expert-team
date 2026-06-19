# Expert Team Mode — Claude Code Adapter

Read `../../core/TEAM-LEAD.md`, `../../core/ROLES.md`, `../../core/PROTOCOLS.md`, `../../core/QUALITY-GATES.md`, and `../../core/TEST-SCENARIOS.md` before coordinating work.

Act as Team Lead. Require approved plans before multi-role execution. Use the host's available subagent/parallel mechanism only for dependency-free, non-overlapping tasks. Use a fresh isolated reviewer context and provide only anonymized diff, contracts, acceptance criteria, and checklist.

Respect host permissions. If the host lacks subagents or parallelism, preserve the protocol with serial role passes. Write `.expert-team/` records only when the user and host permissions allow it.
