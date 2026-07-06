# Phase 7 (Claude Runtime) & Phase 8 (Codex Runtime) 开发计划

> 交接文档，供执行代理（Codex）实施。本文自包含：包含目录结构、接口签名、SDK 用法、测试策略、验收标准。
> 前置状态：Phase 1–6 已完成并 commit（最新 commit `a4e3419` "Add portable graph contract and LangGraph runtime"）。

## 背景与目标

项目是"规范先行、模型无关"的 AI 操作系统。当前状态：

- `runtime/` —— 零依赖参考运行时 + 可复用的 Runtime Kernel（registry/resolver/dispatcher/executor）
- `runtimes/langgraph/` —— LangGraph 图运行时，复用 Kernel，已用 parity 测试对齐参考运行时
- 组件接口定义在 `runtime/interfaces/contracts.py`：`IPlanner` / `IExecutionEngine` / `IReviewEngine` 等
- 到 Phase 6 为止，**没有任何组件调用 LLM**；编排层（runtime）和智能层（engine components）是分离的

**Phase 7/8 的目标**：实现第一批"有智能"的引擎组件，用真实 LLM 驱动 planner / execution / review。

- **Phase 7 = Claude Runtime**：用 Anthropic Claude API 实现三个引擎组件
- **Phase 8 = Codex Runtime**：用 OpenAI API 实现同样的三个组件，**复用 Phase 7 建立的全部与供应商无关的脚手架**

关键架构约束（不可违反）：

1. 引擎组件实现 `runtime/interfaces/contracts.py` 里**已有**的 ABC，因此同一组件必须能**同时**插入 `ReferenceRuntime` 和 `LangGraphRuntime`，**无需修改 Kernel、interfaces、models 或任一 runtime**。
2. LLM 依赖只能进入新的 `engines/` 包，作为 **optional extra**。`runtime/` 的零依赖保证必须保持：不装 `anthropic`/`openai` 时，`runtime/` 和 `runtimes/langgraph/` 仍能独立 import，其测试仍能通过。
3. 智能只存在于**可替换的组件**里，不进 runtime、不进 kernel。切换供应商是配置问题，不是架构问题。

---

## 总体设计：一次写 prompt/parse，两个供应商复用

三个组件（Planner/Execution/Review）的 prompt 构造和响应解析逻辑**与供应商无关**，只写一次放在 `engines/common/`。供应商差异被隔离在一个极薄的 `ChatClient` 适配器里：

```python
class ChatClient(Protocol):
    def complete(self, system: str, user: str) -> str: ...
```

- Phase 7 写完 `engines/common/`（共享基类 + prompt + parse）+ `AnthropicChatClient`。
- Phase 8 **只需新增** `OpenAIChatClient`（一个类，约 15 行）+ 复用同一套 factory 模式。这正是"供应商独立性"的证明。

---

## 目录结构（新增）

```
engines/
├── __init__.py
├── common/
│   ├── __init__.py
│   ├── client.py        # ChatClient Protocol + parse_json_object 助手 + EngineError 异常
│   ├── prompts.py       # build_planner_prompt / build_execution_prompt / build_review_prompt
│   └── components.py     # LLMPlanner / LLMExecutionEngine / LLMReviewEngine（client 无关）
├── claude/              # Phase 7
│   ├── __init__.py
│   ├── client.py        # AnthropicChatClient
│   └── factory.py       # ClaudePlanner() / ClaudeExecutionEngine() / ClaudeReviewEngine()
└── codex/               # Phase 8
    ├── __init__.py
    ├── client.py        # OpenAIChatClient
    └── factory.py       # CodexPlanner() / CodexExecutionEngine() / CodexReviewEngine()
```

`pyproject.toml` 追加：

```toml
[project.optional-dependencies]
# 已有：langgraph、dev
claude = ["anthropic>=0.40"]
codex = ["openai>=1.50"]

[tool.setuptools.packages.find]
include = ["runtime*", "runtimes*", "engines*"]   # 追加 engines*
```

---

## 需要对齐的现有接口与数据模型

组件必须产出与 `runtime/core/components.py` 里 `DefaultPlanner` / `DefaultExecutionEngine` / `DefaultReviewEngine` **相同结构**的对象（只是内容由 LLM 生成）。签名来自 `runtime/interfaces/contracts.py`：

```python
IPlanner.plan(goal, context, capabilities, skills) -> Plan
IExecutionEngine.execute(goal, context, plan, skills) -> ExecutionResult
IReviewEngine.review(goal, context, plan, result) -> ReviewResult
```

数据模型来自 `runtime/models/entities.py`（都是 frozen dataclass）：

- `Goal`: `.objective`, `.constraints: tuple[str,...]`, `.expected_outcome`, `.id`
- `Context`: `.items: tuple[ContextItem,...]`（每项有 `.content`/`.source`/`.kind`）, `.id`
- `Plan(goal_id, steps: tuple[str,...], selected_capability_ids, selected_skill_ids, review_checkpoints, uncertainty, stop_conditions)`
- `Artifact(title, content, goal_id, origin, kind, context_id, review_status, metadata)`
- `ExecutionResult(status, artifacts: tuple[Artifact,...], notes: tuple[str,...])`
- `ReviewResult(status, findings: tuple[str,...], memory_candidates: tuple[str,...])`

`skills` 是 `ISkill` 可迭代对象，取 id 用 `skill.capability().id`（见 `DefaultPlanner`）。

**关键**：`ReviewResult.memory_candidates` 会被 `SimpleMemory.update` 消费写回记忆（见 Phase 6 的 kernel executor），所以 review 返回的 memory_candidates 让整个 Goal→记忆更新闭环自动成立，不需要额外接线。

---

## Phase 7 实施步骤

### Step 1：RFC-0003（治理要求，先过 RFC 再实现）

新建 `docs/rfcs/RFC-0003-llm-engine-components.md`，状态 `Accepted`。要点：

- 动机：为运行时引入第一批 LLM 驱动的可替换引擎组件，验证"智能在组件、编排在 runtime"的边界。
- 设计：`ChatClient` 抽象 + 共享的 LLM 组件基类 + 供应商适配器；组件实现现有 `IPlanner`/`IExecutionEngine`/`IReviewEngine`。
- 边界：不改 kernel/interfaces/models/runtimes；LLM SDK 为 optional extra；组件必须同时兼容两个 runtime。
- 验证：mock/fake client 的确定性测试 + API key 门控的真实示例。
- 更新 `docs/rfcs/README.md` 索引表，加一行 RFC-0003。

### Step 2：`engines/common/`（供应商无关核心）

**`client.py`**：
- `ChatClient` Protocol（`complete(system, user) -> str`）。
- `class EngineError(Exception)` 基类；`class EngineResponseError(EngineError)`（响应无法解析时抛）。
- `parse_json_object(text: str) -> dict`：防御式解析 —— 去掉可能的 ```` ```json ```` 代码围栏，定位第一个 `{` 到最后一个 `}`，`json.loads`；失败抛 `EngineResponseError`（附带原始文本片段便于排错）。

**`prompts.py`**：三个纯函数，把实体序列化成 `(system, user)` 文本对，并明确要求"只返回符合以下结构的 JSON，不要任何解释文字"：
- `build_planner_prompt(goal, context, capabilities, skills)` → 要求 JSON `{"steps": [...], "review_checkpoints": [...], "uncertainty": [...], "stop_conditions": [...]}`
- `build_execution_prompt(goal, context, plan, skills)` → 要求 JSON `{"title": "...", "content": "...", "notes": [...]}`
- `build_review_prompt(goal, context, plan, result)` → 要求 JSON `{"status": "accepted" | "changes_requested", "findings": [...], "memory_candidates": [...]}`

**`components.py`**：三个类，构造函数都是 `__init__(self, client: ChatClient)`，不含任何供应商代码。
- `LLMPlanner(IPlanner)`：调 `build_planner_prompt` → `client.complete` → `parse_json_object` → 构造 `Plan`。`selected_capability_ids`/`selected_skill_ids` 从入参的 capabilities/skills 取 id 记录（LLM 只决定 steps，id 由代码填，和 `DefaultPlanner` 行为一致）。
- `LLMExecutionEngine(IExecutionEngine)`：产出一个 `Artifact(origin="LLMExecutionEngine", goal_id=goal.id, context_id=context.id, metadata={"plan_id": plan.id})`，返回 `ExecutionResult(status="completed", artifacts=(artifact,), notes=...)`。
- `LLMReviewEngine(IReviewEngine)`：返回 `ReviewResult(status=..., findings=..., memory_candidates=...)`；`status` 只接受 `"accepted"`/`"changes_requested"`，其它值归一化为 `"changes_requested"`。

错误处理规则（统一）：SDK/网络错误让其向上传播为 `EngineError`（fail fast）；响应存在但无法解析 → `EngineResponseError`。不要用 try/except 吞掉错误后返回假数据。

### Step 3：`engines/claude/`

**`client.py` —— `AnthropicChatClient`（实现 ChatClient）**：

```python
import anthropic

class AnthropicChatClient:
    def __init__(self, model: str = "claude-opus-4-8", max_tokens: int = 4096, client=None):
        self._client = client or anthropic.Anthropic()  # 读 ANTHROPIC_API_KEY 环境变量
        self._model = model
        self._max_tokens = max_tokens

    def complete(self, system: str, user: str) -> str:
        response = self._client.messages.create(
            model=self._model,
            max_tokens=self._max_tokens,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        return "".join(b.text for b in response.content if b.type == "text")
```

**`factory.py`**：
```python
def ClaudePlanner(**kwargs) -> LLMPlanner:
    return LLMPlanner(AnthropicChatClient(**kwargs))
# ClaudeExecutionEngine / ClaudeReviewEngine 同理
```

**`__init__.py`** 导出 `ClaudePlanner`/`ClaudeExecutionEngine`/`ClaudeReviewEngine`/`AnthropicChatClient`。

### Step 4：测试（Phase 7）

- `tests/test_llm_engine_components.py`：定义 `FakeChatClient`（返回预置 JSON 字符串），验证三个组件产出结构正确的 `Plan`/`ExecutionResult`/`ReviewResult`；验证 `parse_json_object` 对代码围栏、前后缀噪音的处理；验证畸形 JSON 抛 `EngineResponseError`。**无网络、确定性。**
- `tests/test_llm_engine_integration.py`：用 `FakeChatClient` 驱动的三个组件插入 `ReferenceRuntime`，跑一个 Goal，断言 lifecycle 完成、artifact 存在、review 的 memory_candidates 流入 `completion.memory_updates`。再用 `pytest.importorskip("langgraph")` 对 `LangGraphRuntime` 跑同样断言 —— 证明同一组件在两个 runtime 里都能用。
- `tests/test_claude_client.py`：`pytest.importorskip("anthropic")`；构造一个 stub anthropic client（`messages.create` 是可断言的假对象，返回带 `.content=[block(type="text", text=...)]` 的假响应），注入 `AnthropicChatClient(client=stub)`，断言：调用参数含 `model="claude-opus-4-8"`、**不含** `temperature`/`top_p`/`top_k`/`thinking`、messages 结构正确、返回文本正确拼接。**无网络。**

### Step 5：真实 API 示例（Phase 7）

`examples/claude_engine_lifecycle.py`：
- 若 `os.environ.get("ANTHROPIC_API_KEY")` 为空，打印提示并 `return`（不报错）。
- 否则用 `ClaudePlanner()`/`ClaudeExecutionEngine()`/`ClaudeReviewEngine()` 构造 `ReferenceRuntime`，跑一个真实 Goal，打印 plan steps、artifact、review 状态与 findings。

### Step 6：文档同步（Phase 7）

- `README.md`：目录结构加 `engines/`；说明 `pip install -e ".[claude,dev]"`；更新 Current Status。
- `ARCHITECTURE.md`：新增 "LLM Engine Components" 小节，说明智能层与编排层分离、组件跨 runtime 复用。
- `ROADMAP.md`：M7 已在 Phase 6 写好为 "Claude Runtime"，把 Status 标为完成。
- commit（分 RFC 一批、实现+测试+示例+文档一批）。

---

## Phase 8 实施步骤（复用 Phase 7）

### Step 1：RFC-0004

`docs/rfcs/RFC-0004-codex-engine-components.md`（Accepted）：动机=用第二个供应商证明供应商独立性；设计=复用 `engines/common/` 的全部脚手架，只新增 `OpenAIChatClient`；更新 RFC 索引。

### Step 2：`engines/codex/`

**`client.py` —— `OpenAIChatClient`（实现 ChatClient）**。骨架如下，**exact 模型 ID 和参数由执行代理按 OpenAI 当前 SDK 确认**（本计划不对 OpenAI 接口做权威约束）：

```python
from openai import OpenAI

class OpenAIChatClient:
    def __init__(self, model: str = "<执行代理选择当前可用模型>", client=None):
        self._client = client or OpenAI()  # 读 OPENAI_API_KEY 环境变量
        self._model = model

    def complete(self, system: str, user: str) -> str:
        resp = self._client.chat.completions.create(
            model=self._model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        )
        return resp.choices[0].message.content or ""
```

可选加固：OpenAI 支持 `response_format={"type": "json_object"}` 强制 JSON，可用于降低解析失败率。

**`factory.py`**：`CodexPlanner()`/`CodexExecutionEngine()`/`CodexReviewEngine()`，模式与 `engines/claude/factory.py` 完全相同，只换 client。

### Step 3：测试与示例（Phase 8）

- `tests/test_codex_client.py`：`pytest.importorskip("openai")` + stub openai client，断言参数与返回拼接。
- `examples/codex_engine_lifecycle.py`：`OPENAI_API_KEY` 门控，结构照抄 claude 示例。
- 复用已有的 `test_llm_engine_components.py` / `test_llm_engine_integration.py`（它们是供应商无关的，无需改）。

### Step 4：文档 + commit

README/ARCHITECTURE/ROADMAP(M8) 同步；commit。

---

## ⚠️ Claude API 硬性正确性清单（Phase 7 必读，避免用到过时写法）

已核对当前 Anthropic 文档，执行代理写 `engines/claude/` 时务必遵守：

- **模型 ID 用精确字符串 `claude-opus-4-8`，不加任何日期后缀。** 这是当前推荐的默认高能力模型。
- **绝不向 `claude-opus-4-8` 传 `temperature` / `top_p` / `top_k`** —— 这些参数在该模型上已移除，传了会返回 **400**。
- **绝不传 `thinking={"type": "enabled", "budget_tokens": N}`** —— 同样 400。若确实需要推理深度，可选用 `thinking={"type": "adaptive"}` 和/或 `output_config={"effort": "medium"}`；但对结构化 JSON 任务默认**都不传**，保持最简。
- SDK：`pip install anthropic`；`anthropic.Anthropic()` 自动读取 `ANTHROPIC_API_KEY` 环境变量（不要在代码里硬编码 key）。
- 调用形态：`client.messages.create(model=..., max_tokens=..., system=<str>, messages=[{"role": "user", "content": <str>}])`。
- 读响应：`response.content` 是内容块列表，取文本要 `"".join(b.text for b in response.content if b.type == "text")`，不能假设 `response.content[0].text`。
- `max_tokens=4096` 对这些结构化输出够用；非流式，远低于超时阈值，无需 streaming。
- 结构化 JSON：默认用"prompt 要求返回 JSON + 防御式解析"。可选加固：`output_config={"format": {"type": "json_schema", "schema": {...}}}`（`claude-opus-4-8` 支持，保证返回合法 JSON），但这会把 schema 耦合进 client，**保持可选**、不作为默认。
- 错误处理：捕获 SDK 的 typed 异常（`anthropic.RateLimitError`、`anthropic.APIStatusError` 等）；SDK 对 429/5xx 已自动重试。

> OpenAI/Codex 侧（Phase 8）不在本清单约束范围内 —— 执行代理请按 OpenAI 官方当前 SDK 的模型 ID 与参数写 `OpenAIChatClient`，其余（共享基类、prompt、parse、factory、测试模式）都是 Phase 7 已建立的供应商无关部分，直接复用。

---

## 验收标准

Phase 7：
1. `pip install -e ".[claude,dev]"` 后 `pytest` 全绿（fake/stub 测试，无网络）。
2. 干净环境（只装 `.[dev]`，不装 anthropic）下 `pytest` 仍全绿（engine 测试被 importorskip 跳过）—— 零依赖保证不破。
3. 同一组组件在 `ReferenceRuntime` 和 `LangGraphRuntime` 里都能跑通完整 lifecycle（集成测试证明）。
4. 设 `ANTHROPIC_API_KEY` 后 `python examples/claude_engine_lifecycle.py` 产出真实的被 review 的 artifact。
5. 未修改 `spec/`、`interfaces/`、`runtime/`、`runtimes/` 的任何现有语义。

Phase 8：
1. `pip install -e ".[codex,dev]"` 后 `pytest` 全绿。
2. `OpenAIChatClient` 是唯一新增的供应商代码；`engines/common/` 一行未改。
3. 设 `OPENAI_API_KEY` 后 codex 示例产出真实 artifact。

---

## 给执行代理的落地顺序

1. 读 `runtime/interfaces/contracts.py`、`runtime/models/entities.py`、`runtime/core/components.py`（对齐输出结构）、`runtime/core/engine.py` 和 `runtimes/langgraph/runtime.py`（看组件如何被注入）。
2. Phase 7：RFC-0003 → `engines/common/` → `engines/claude/` → 测试 → 示例 → 文档 → commit。
3. Phase 8：RFC-0004 → `engines/codex/` → 测试 → 示例 → 文档 → commit。
4. 每个 Phase 结束跑满验收标准再 commit。
