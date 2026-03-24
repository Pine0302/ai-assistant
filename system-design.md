# 🧠 AI Knowledge Assistant（RAG + Skill + Prompt）工程实现规范

---

# 🎯 一、项目目标

构建一个**最小可用的 AI 知识库助手内核**，具备以下能力：

1. 基于用户问题进行知识库检索（RAG）
2. 使用 Skill 控制 AI 行为
3. 构建结构化 Prompt
4. 调用 LLM（Minimax）生成回答

---

# 🧭 二、系统分层（必须严格遵守）

```text
用户输入
  ↓
AI Assistant（本项目）
  ↓
RAG System（已有系统，作为依赖）
  ↓
LLM（Minimax）
```

---

## ❗分层职责（强约束）

### 🟢 RAG System（外部依赖）

* 负责：检索 + rerank + context构建
* 提供接口：返回 context 字符串
* ❌ 不允许：

  * 拼接 prompt
  * 调用 LLM

---

### 🔵 AI Assistant（本项目）

负责：

* Skill加载
* Prompt构建
* 控制是否使用RAG
* 调用LLM

---

### 🔴 LLM

* 只负责生成文本
* 不参与任何逻辑控制

---

# 📁 三、项目结构（必须按此实现）

```text
ai-assistant/

├── main.py                     # 主入口（ask函数）
├── config.py                   # 配置（API key等）

├── rag/
│   └── rag_adapter.py          # 对接 rag-system（适配层）

├── skill/
│   └── skill_loader.py         # Skill加载与解析

├── skills/
│   ├── qa.md
│   ├── summary.md
│   └── code_review.md

├── prompt/
│   └── prompt_builder.py       # Prompt构建核心

├── llm/
│   └── minimax_client.py       # LLM调用

└── tests/
    └── test_cases.md           # 测试用例说明
```

---

# 🧩 四、模块设计规范

---

## 🟢 1️⃣ RAG Adapter（rag_adapter.py）

### 🎯 职责

将现有 rag-system 封装为统一接口

---

### ✅ 接口定义（必须实现）

```text
search(query: str) -> str
```

---

### 行为要求

* 调用 rag-system 的 retrieve_with_debug
* 返回最终 context 字符串
* 不返回结构化数据

---

### ⚠️ 限制

* ❌ 不修改 rag-system
* ❌ 不暴露 chunks / scores
* ❌ 不引入 prompt 逻辑

---

---

## 🟡 2️⃣ Skill Loader（skill_loader.py）

### 🎯 职责

从 Markdown 文件加载 Skill

---

### ✅ Skill 文件格式（强约束）

```text
# Role
...

# Instruction
...

# Output Format
...
```

---

### ✅ 接口定义

```text
load_skill(skill_name: str) -> dict
```

返回：

```text
{
  "role": str,
  "instruction": str,
  "output_format": str
}
```

---

### ⚠️ 规则

* 必须严格解析三个 section
* 缺失字段必须报错
* 不支持变量替换（禁止模板引擎）

---

---

## 🔵 3️⃣ Prompt Builder（核心模块）

### 🎯 职责

构建最终 Prompt

---

### ✅ 接口定义

```text
build_prompt(skill: dict, question: str, context: str) -> str
```

---

### ✅ Prompt结构（强制）

```text
# Role
{role}

# Context
{context}      （如果为空则不出现）

# User Question
{question}

# Instruction
{instruction}

# Output Format
{output_format}
```

---

### ⚠️ 关键规则（必须实现）

1. Context 可选
2. 顺序不可改变
3. 不添加额外说明文字
4. 各 section 用空行分隔

---

---

## 🔴 4️⃣ LLM Client（minimax_client.py）

### 🎯 职责

调用 Minimax API

---

### ✅ 接口定义

```text
generate(prompt: str) -> str
```

---

### 要求

* 使用 HTTP 请求
* 支持参数：

  * temperature（默认0.7）
* 返回纯文本

---

---

## ⚙️ 五、主流程设计（main.py）

---

### 🎯 核心函数

```text
ask(question: str, skill: str, use_rag: bool) -> str
```

---

### 流程（必须一致）

```text
1. 加载 skill
2. 如果 use_rag = True → 调用 RAG 获取 context
3. 构建 prompt
4. 调用 LLM
5. 返回结果
```

---

### ⚠️ 限制

* 不做自动 skill 选择
* 不做多轮对话
* 不做缓存

---

# 🧪 六、测试规范（必须通过）

---

## 🟢 测试1：基础LLM

输入：

```text
use_rag=False
```

要求：

* 正常返回

---

## 🟢 测试2：Skill控制

不同 skill 输出风格不同

---

## 🟢 测试3：RAG效果

* 有RAG → 更具体
* 无RAG → 泛化

---

## 🔴 测试4：幻觉控制（必须通过）

输入一个知识库没有的问题

要求：

```text
回答“无法确定”
```

---

## 🟢 测试5：Prompt结构验证

打印 prompt，必须符合模板结构

---

# ⚠️ 七、实现约束（强制）

---

## ❌ 禁止实现

* registry
* router
* MCP
* 多技能自动选择
* agent逻辑

---

## ❌ 禁止行为

* 在 RAG 中拼 prompt
* 在 LLM 中做逻辑判断
* Skill 中使用变量模板

---

## ✅ 必须保证

* 模块解耦
* 接口清晰
* 可单独测试

---

# 🚀 八、阶段目标（验收标准）

完成后必须满足：

1. ask() 可调用
2. RAG 可开关
3. Skill 可切换
4. Prompt稳定
5. 无明显幻觉

---

# 🎯 九、未来扩展（当前不实现）

* 引用来源
* 置信度计算
* 多文档推理增强
* Obsidian集成

---

# ✅ 最终目标

实现一个：

👉 可控、稳定、可扩展的 AI 知识库助手核心引擎

