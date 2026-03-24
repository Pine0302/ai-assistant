import sys
from config import DEBUG
from skill.skill_loader import load_skill
from rag.rag_adapter import search as rag_search
from prompt.prompt_builder import build_prompt
from llm.minimax_client import generate


def ask(question: str, skill: str = "qa", use_rag: bool = True) -> str:
    """
    核心函数：处理用户问题并返回答案

    流程：
    1. 加载 skill
    2. 如果 use_rag=True → 调用 RAG 获取 context
    3. 构建 prompt
    4. 调用 LLM
    5. 返回结果
    """
    loaded_skill = load_skill(skill)

    context = ""
    if use_rag:
        context = rag_search(question)

    prompt = build_prompt(loaded_skill, question, context)

    if DEBUG:
        print("\n--- DEBUG INFO ---")
        print(f"Skill: {skill}")
        print(f"Use RAG: {use_rag}")
        if context:
            print(f"Context: {context[:200]}..." if len(context) > 200 else f"Context: {context}")
        print(f"\n--- PROMPT ---")
        print(prompt)
        print("--- END PROMPT ---\n")

    answer = generate(prompt)
    return answer


if __name__ == "__main__":
    if len(sys.argv) > 1:
        question = sys.argv[1]
        print(ask(question))
    else:
        question = input("请输入问题：")
        print(ask(question))
