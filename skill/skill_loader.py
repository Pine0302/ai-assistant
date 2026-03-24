import re
from pathlib import Path


def load_skill(skill_name: str) -> dict:
    """
    从 Markdown 文件加载 Skill
    必须严格解析三个 section: # Role, # Instruction, # Output Format
    """
    skill_path = Path(__file__).parent.parent / "skills" / f"{skill_name}.md"

    if not skill_path.exists():
        raise ValueError(f"Skill '{skill_name}' not found at {skill_path}")

    content = skill_path.read_text()

    role = _extract_section(content, "Role")
    instruction = _extract_section(content, "Instruction")
    output_format = _extract_section(content, "Output Format")

    if not all([role, instruction, output_format]):
        missing = []
        if not role:
            missing.append("# Role")
        if not instruction:
            missing.append("# Instruction")
        if not output_format:
            missing.append("# Output Format")
        raise ValueError(f"Skill '{skill_name}' missing sections: {', '.join(missing)}")

    return {
        "role": role.strip(),
        "instruction": instruction.strip(),
        "output_format": output_format.strip()
    }


def _extract_section(content: str, section_name: str) -> str:
    """提取指定 section 的内容"""
    pattern = rf"#\s*{section_name}\s*\n(.*?)(?=\n#\s|\Z)"
    match = re.search(pattern, content, re.DOTALL | re.IGNORECASE)
    return match.group(1).strip() if match else ""
