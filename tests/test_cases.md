# 测试用例说明

## 测试1：基础LLM
**目的**：验证 LLM 调用是否正常工作

```python
ask("你好", use_rag=False)
```

**预期**：正常返回回答

---

## 测试2：Skill控制
**目的**：验证不同 Skill 产生不同风格的输出

```python
ask("什么是设计模式？", skill="qa", use_rag=False)
ask("什么是设计模式？", skill="summary", use_rag=False)
ask("什么是设计模式？", skill="code_review", use_rag=False)
```

**预期**：三种 Skill 产生明显不同风格的回答

---

## 测试3：RAG效果
**目的**：验证 RAG 是否提供上下文

```python
ask("项目使用的技术栈是什么？", use_rag=True)
ask("项目使用的技术栈是什么？", use_rag=False)
```

**预期**：
- 有 RAG → 回答更具体，引用知识库内容
- 无 RAG → 回答更泛化

---

## 测试4：幻觉控制（必须通过）
**目的**：验证当知识库没有相关信息时的处理

```python
ask("公司2025年的营收是多少？", use_rag=True)
```

**预期**：返回"无法确定"或"信息不足"

---

## 测试5：Prompt结构验证
**目的**：验证 Prompt 格式符合规范

```bash
DEBUG=true python main.py "你好"
```

**预期**：打印的 Prompt 包含以下 section（顺序固定）：
1. # Role
2. # Context（可选）
3. # User Question
4. # Instruction
5. # Output Format
