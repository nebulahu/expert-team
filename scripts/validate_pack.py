"""Validate the portable Expert Team Mode pack.

This script verifies that required Markdown files exist, are UTF-8 without a BOM,
and that each platform adapter loads the platform-neutral core protocol.
"""

from __future__ import annotations

from pathlib import Path
import sys
import tomllib


REQUIRED_FILES = (
    "README.md",
    "core/TEAM-LEAD.md",
    "core/ROLES.md",
    "core/PROTOCOLS.md",
    "core/QUALITY-GATES.md",
    "core/TEST-SCENARIOS.md",
    "adapters/codex/SKILL.md",
    "adapters/claude-code/CLAUDE.md",
    "adapters/opencode/AGENTS.md",
    "examples/order-filter-task.md",
)

REQUIRED_AGENT_FILES = (
    ".codex/agents/team-lead.toml",
    ".codex/agents/product-manager.toml",
    ".codex/agents/designer.toml",
    ".codex/agents/frontend-engineer.toml",
    ".codex/agents/backend-engineer.toml",
    ".codex/agents/qa-engineer.toml",
    ".codex/agents/code-reviewer.toml",
    ".codex/agents/red-team-reviewer.toml",
)

REQUIRED_AGENT_KEYS = ("name", "description", "developer_instructions")

ADAPTERS = (
    "adapters/codex/SKILL.md",
    "adapters/claude-code/CLAUDE.md",
    "adapters/opencode/AGENTS.md",
)

QUALITY_TERMS = (
    "Independent review gate",
    "Comment and documentation gate",
    "mock",
    "seed data",
    "red-team review",
)


def read_utf8_without_bom(path: Path) -> str:
    """Return UTF-8 text and reject files that use a UTF-8 BOM or invalid encoding.

    Args:
        path: Markdown file to inspect.

    Returns:
        The decoded UTF-8 content.

    Raises:
        ValueError: If the file starts with a UTF-8 BOM or is not valid UTF-8.
    """
    content = path.read_bytes()
    if content.startswith(b"\xef\xbb\xbf"):
        raise ValueError("UTF-8 BOM is not allowed")
    return content.decode("utf-8")


def main(root: Path) -> int:
    """Validate all required files and report every detected violation.

    Args:
        root: Root directory of the Expert Team Mode pack.

    Returns:
        Zero when validation succeeds; one when any requirement fails.
    """
    failures: list[str] = []
    for relative_path in REQUIRED_FILES:
        path = root / relative_path
        if not path.is_file():
            failures.append(f"missing: {relative_path}")
            continue
        try:
            read_utf8_without_bom(path)
        except (UnicodeDecodeError, ValueError) as error:
            failures.append(f"encoding: {relative_path}: {error}")

    config_path = root / ".codex/config.toml"
    if not config_path.is_file():
        failures.append("missing: .codex/config.toml")
    else:
        try:
            config = tomllib.loads(read_utf8_without_bom(config_path))
            if not isinstance(config.get("agents"), dict):
                failures.append("config missing [agents] table")
        except (tomllib.TOMLDecodeError, UnicodeDecodeError, ValueError) as error:
            failures.append(f"invalid config TOML: {error}")

    for relative_path in REQUIRED_AGENT_FILES:
        path = root / relative_path
        if not path.is_file():
            failures.append(f"missing: {relative_path}")
            continue
        try:
            agent = tomllib.loads(read_utf8_without_bom(path))
            missing_keys = [key for key in REQUIRED_AGENT_KEYS if not agent.get(key)]
            if missing_keys:
                failures.append(f"agent missing keys: {relative_path}: {', '.join(missing_keys)}")
        except (tomllib.TOMLDecodeError, UnicodeDecodeError, ValueError) as error:
            failures.append(f"invalid agent TOML: {relative_path}: {error}")

    for relative_path in ADAPTERS:
        path = root / relative_path
        if path.is_file() and "core/" not in read_utf8_without_bom(path):
            failures.append(f"adapter does not load core: {relative_path}")

    gates = root / "core/QUALITY-GATES.md"
    if gates.is_file():
        content = read_utf8_without_bom(gates)
        for term in QUALITY_TERMS:
            if term not in content:
                failures.append(f"quality gate missing term: {term}")

    if failures:
        print("FAIL")
        print("\n".join(failures))
        return 1
    print(f"PASS: {len(REQUIRED_FILES)} pack files and {len(REQUIRED_AGENT_FILES)} Codex agents validated")
    return 0


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[1]
    raise SystemExit(main(target))
