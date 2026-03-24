# AI Knowledge Assistant 开发与测试文档

## 一、项目概述

**项目名称**: AI Knowledge Assistant
**项目目标**: 构建一个最小可用的 AI 知识库助手内核
**技术栈**: Python 3.10+, Minimax LLM

### 系统架构

```
用户输入
  ↓
AI Assistant（本项目）
  ↓
RAG System（外部依赖）
  ↓
LLM（Minimax）
```

---

## 二、项目结构

```
ai-assistant/
├── main.py                     # 主入口（ask函数）
├── config.py                   # 配置
├── rag/
│   └── rag_adapter.py          # RAG适配器
├── skill/
│   └── skill_loader.py         # Skill加载器
├── skills/
│   ├── qa.md                   # 问答Skill
│   ├── summary.md              # 摘要Skill
│   └── code_review.md          # 代码审查Skill
├── prompt/
│   └── prompt_builder.py       # Prompt构建器
├── llm/
│   └── minimax_client.py       # LLM调用
└── tests/
    ├── test_cases.md           # 测试用例说明
    └── test_report.md          # 测试报告
```

---

## 三、模块说明

### 1. config.py
**功能**: 配置管理

```python
import os

MINIMAX_API_KEY = os.getenv("MINIMAX_API_KEY")      # 必填
MODEL_NAME = os.getenv("MODEL_NAME", "abab6.5s-chat")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
```

### 2. llm/minimax_client.py
**功能**: 调用 Minimax API

```python
def generate(prompt: str, temperature: float = 0.7) -> str
```

### 3. skill/skill_loader.py
**功能**: 加载并解析 Skill Markdown 文件

```python
def load_skill(skill_name: str) -> dict
# 返回: {"role": str, "instruction": str, "output_format": str}
```

**Skill 文件格式**:
```markdown
# Role
...

# Instruction
...

# Output Format
...
```

### 4. rag/rag_adapter.py
**功能**: 对接外部 RAG System

```python
def search(query: str) -> str
# 返回 context 字符串（import 方式调用，非 HTTP）
```

### 5. prompt/prompt_builder.py
**功能**: 构建最终 Prompt

```python
def build_prompt(skill: dict, question: str, context: str = "") -> str
```

**Prompt 结构**:
```
# Role
{role}

# Context          ← 可选
{context}

# User Question
{question}

# Instruction
{instruction}

# Output Format
{output_format}
```

### 6. main.py
**功能**: 主入口

```python
def ask(question: str, skill: str = "qa", use_rag: bool = True) -> str
```

**流程**:
1. 加载 skill
2. 如果 use_rag=True → 调用 RAG 获取 context
3. 构建 prompt
4. 调用 LLM
5. 返回结果

---

## 四、环境配置

### 环境变量

| 变量名 | 必填 | 默认值 | 说明 |
|--------|------|--------|------|
| MINIMAX_API_KEY | 是 | - | Minimax API Key |
| MODEL_NAME | 否 | abab6.5s-chat | 模型名称 |
| DEBUG | 否 | false | 调试模式 |

### 安装依赖

```bash
pip install requests
```

---

## 五、使用方式

### CLI 交互

```bash
# 交互式输入
python main.py

# 命令行参数
python main.py "你的问题"

# 调试模式
DEBUG=true python main.py "问题"
```

### 代码调用

```python
from main import ask

# 基础调用
answer = ask("什么是Python？")

# 指定 skill
answer = ask("什么是Python？", skill="summary")

# 关闭 RAG
answer = ask("什么是Python？", use_rag=False)
```

---

## 六、已实现的 Skill

### qa.md（问答）
专注于基于上下文的知识库问答

### summary.md（摘要）
长文本摘要和核心要点提取

### code_review.md（代码审查）
代码问题发现和改进建议
