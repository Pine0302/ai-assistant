def build_prompt(skill: dict, question: str, context: str = "") -> str:
    """
    构建最终 Prompt
    顺序：Role → Context（可选）→ User Question → Instruction → Output Format
    """
    parts = []

    parts.append(f"# Role\n{skill['role']}")

    if context:
        parts.append(f"# Context\n{context}")

    parts.append(f"# User Question\n{question}")
    parts.append(f"# Instruction\n{skill['instruction']}")
    parts.append(f"# Output Format\n{skill['output_format']}")

    return "\n\n".join(parts)
