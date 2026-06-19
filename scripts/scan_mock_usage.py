"""Report mock-related patterns in common JavaScript/TypeScript and Python test files.

Use this report during independent review. Findings are not automatically acceptable:
each must be removed or documented as an approved unit-test-only exception.
"""

from __future__ import annotations

from pathlib import Path
import re
import sys


PATTERNS = (
    (r"jest\.mock\s*\(", "warning", "jest.mock"),
    (r"\.mock(?:Resolved|Return)Value\s*\(", "error", "mock return value"),
    (r"unittest\.mock|mock\.patch|@patch", "warning", "Python patch/mock"),
    (r"MagicMock|AsyncMock", "error", "Python mock object"),
    (r":memory:|sqlite:///:memory:", "error", "in-memory database"),
    (r"nock\s*\(|\bmsw\b|setupServer", "warning", "network interceptor"),
    (r"faker|factory_boy|Factory\.create", "warning", "fake-data factory"),
)

TEST_SUFFIXES = (".test.js", ".test.ts", ".test.tsx", ".spec.js", ".spec.ts", ".spec.tsx", "_test.py", "_spec.py")


def is_test_file(path: Path) -> bool:
    """Return whether a path uses a supported test-file naming convention.

    Args:
        path: File candidate found during recursive scanning.

    Returns:
        True only for recognized JavaScript, TypeScript, or Python test names.
    """
    return path.name.endswith(TEST_SUFFIXES)


def main(root: Path) -> int:
    """Scan test files and return nonzero for error-level mock patterns.

    Args:
        root: Test directory to scan recursively.

    Returns:
        One if error findings exist; zero otherwise.
    """
    findings: list[tuple[str, Path, int, str]] = []
    for path in root.rglob("*"):
        if not path.is_file() or not is_test_file(path):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            print(f"WARNING {path}: skipped non-UTF-8 test file")
            continue
        for expression, severity, description in PATTERNS:
            for match in re.finditer(expression, text, flags=re.IGNORECASE):
                line = text.count("\n", 0, match.start()) + 1
                findings.append((severity, path, line, description))

    for severity, path, line, description in findings:
        print(f"{severity.upper()} {path}:{line} {description}")
    errors = sum(severity == "error" for severity, *_ in findings)
    print(f"Findings: {len(findings)}; errors: {errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python scan_mock_usage.py <test-directory>")
        raise SystemExit(2)
    raise SystemExit(main(Path(sys.argv[1])))
