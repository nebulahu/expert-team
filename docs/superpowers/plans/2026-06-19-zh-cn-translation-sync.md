# 中文镜像自动同步 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 建立受保护 Markdown 片段的增量中文镜像生成、校验及维护说明。

**Architecture:** Python 标准库脚本发现英文 Markdown 源、以 SHA-256 清单判定变更，并通过可配置 OpenAI 兼容接口翻译。生成前将不可翻译片段令牌化；独立校验器检查镜像、清单、编码与令牌完整性。

**Tech Stack:** Python 3 标准库、unittest、OpenAI 兼容 Chat Completions HTTP API、Markdown。

---

### Task 1: 编写保护与增量判定测试

**Files:**
- Create: `tests/test_sync_zh_cn.py`
- Create: `scripts/sync_zh_cn.py`

- [ ] **Step 1: 写出失败测试**

```python
def test_protect_and_restore_preserves_code_urls_and_inline_code():
    source = "Visit https://example.test.\n\n```sh\npython scripts/tool.py\n```\nUse `core/ROLES.md`.\n"
    protected, tokens = protect_fragments(source)
    assert "https://example.test" not in protected
    assert restore_fragments(protected, tokens) == source

def test_needs_translation_changes_when_source_hash_changes(tmp_path):
    manifest = {"README.md": {"source_sha256": "old"}}
    assert needs_translation("README.md", "new", manifest)
    assert not needs_translation("README.md", "old", manifest)
```

- [ ] **Step 2: 运行测试，确认因模块缺失失败**

Run: `python -m unittest tests/test_sync_zh_cn.py -v`

Expected: FAIL with `ModuleNotFoundError` for `scripts.sync_zh_cn`.

- [ ] **Step 3: 实现最小保护与哈希函数**

```python
def needs_translation(relative_path: str, source_hash: str, manifest: dict) -> bool:
    return manifest.get(relative_path, {}).get("source_sha256") != source_hash

def protect_fragments(text: str) -> tuple[str, dict[str, str]]:
    # Replace fenced blocks, inline code, and URLs by deterministic placeholders.
    ...

def restore_fragments(text: str, tokens: dict[str, str]) -> str:
    for token, original in tokens.items():
        text = text.replace(token, original)
    return text
```

- [ ] **Step 4: 运行测试，确认通过**

Run: `python -m unittest tests/test_sync_zh_cn.py -v`

Expected: PASS (2 tests).

### Task 2: 实现同步命令与翻译接口

**Files:**
- Modify: `scripts/sync_zh_cn.py`
- Modify: `tests/test_sync_zh_cn.py`

- [ ] **Step 1: 写出失败测试**

```python
def test_sync_writes_only_changed_document_and_manifest(tmp_path):
    source = tmp_path / "README.md"
    source.write_text("# Title\n", encoding="utf-8")
    calls = []
    sync_tree(tmp_path, translate=lambda text: calls.append(text) or "# 标题\n")
    assert (tmp_path / "zh-CN" / "README.md").read_text(encoding="utf-8") == "# 标题\n"
    sync_tree(tmp_path, translate=lambda text: (_ for _ in ()).throw(AssertionError()))
    assert calls == ["# Title\n"]
```

- [ ] **Step 2: 运行测试，确认 `sync_tree` 缺失失败**

Run: `python -m unittest tests/test_sync_zh_cn.py -v`

Expected: FAIL with an import or attribute error naming `sync_tree`.

- [ ] **Step 3: 实现同步与配置 HTTP 翻译器**

```python
def sync_tree(root: Path, translate: Callable[[str], str]) -> list[str]:
    # Discover managed Markdown, translate changed sources atomically, then update manifest.
    ...

def translate_with_api(text: str, endpoint: str, api_key: str, model: str) -> str:
    # POST /chat/completions with temperature 0 and return choices[0].message.content.
    ...
```

- [ ] **Step 4: 运行测试，确认通过**

Run: `python -m unittest tests/test_sync_zh_cn.py -v`

Expected: PASS (3 tests).

### Task 3: 实现独立同步校验器

**Files:**
- Create: `scripts/validate_translation_sync.py`
- Modify: `tests/test_sync_zh_cn.py`

- [ ] **Step 1: 写出失败测试**

```python
def test_validate_reports_outdated_mirror(tmp_path):
    (tmp_path / "README.md").write_text("# Source\n", encoding="utf-8")
    (tmp_path / "zh-CN").mkdir()
    (tmp_path / "zh-CN" / "README.md").write_text("# 来源\n", encoding="utf-8")
    assert validate_tree(tmp_path) == ["outdated: README.md"]
```

- [ ] **Step 2: 运行测试，确认校验模块缺失失败**

Run: `python -m unittest tests/test_sync_zh_cn.py -v`

Expected: FAIL with `ModuleNotFoundError` for `scripts.validate_translation_sync`.

- [ ] **Step 3: 实现校验函数和命令行入口**

```python
def validate_tree(root: Path) -> list[str]:
    # Report missing mirrors, stale source hashes, invalid manifest, BOM, and missing protected fragments.
    ...

if __name__ == "__main__":
    errors = validate_tree(Path(sys.argv[1]) if len(sys.argv) == 2 else Path.cwd())
    print("PASS" if not errors else "FAIL\n" + "\n".join(errors))
    raise SystemExit(bool(errors))
```

- [ ] **Step 4: 运行测试，确认通过**

Run: `python -m unittest tests/test_sync_zh_cn.py -v`

Expected: PASS (4 tests).

### Task 4: 生成中文镜像与维护文档

**Files:**
- Create: `zh-CN/README.md`
- Create: `zh-CN/adapters/claude-code/CLAUDE.md`
- Create: `zh-CN/adapters/codex/SKILL.md`
- Create: `zh-CN/adapters/opencode/AGENTS.md`
- Create: `zh-CN/core/PROTOCOLS.md`
- Create: `zh-CN/core/QUALITY-GATES.md`
- Create: `zh-CN/core/ROLES.md`
- Create: `zh-CN/core/TEAM-LEAD.md`
- Create: `zh-CN/core/TEST-SCENARIOS.md`
- Create: `zh-CN/examples/order-filter-task.md`
- Create: `zh-CN/.translation-manifest.json`
- Create: `docs/中文同步说明.md`

- [ ] **Step 1: 用注入的确定性翻译器写出镜像完整性失败测试**

```python
def test_repository_mirror_contains_every_managed_source():
    errors = validate_tree(Path(__file__).resolve().parents[1])
    assert errors == []
```

- [ ] **Step 2: 运行测试，确认当前缺少镜像而失败**

Run: `python -m unittest tests/test_sync_zh_cn.py -v`

Expected: FAIL listing missing Chinese mirrors.

- [ ] **Step 3: 配置翻译接口并运行同步，撰写中文操作说明**

```powershell
$env:TRANSLATION_API_KEY = '<key>'
$env:TRANSLATION_API_ENDPOINT = 'https://api.openai.com/v1/chat/completions'
$env:TRANSLATION_MODEL = 'gpt-5'
python scripts/sync_zh_cn.py .
```

- [ ] **Step 4: 运行全量测试、同步校验和原包校验**

Run: `python -m unittest discover -s tests -v; python scripts/validate_translation_sync.py .; python scripts/validate_pack.py .`

Expected: all tests PASS; both validators print PASS.

- [ ] **Step 5: 提交变更**

```bash
git add scripts tests zh-CN docs
git commit -m "feat: add automated Chinese documentation mirror"
```
