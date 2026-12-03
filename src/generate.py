"""Generation harness for discharge-instruction readability experiments."""

CONDITIONS = ("zero_shot", "grade6_prompt", "teach_back", "human_written")


def build_prompt(condition: str, discharge_summary: str) -> str:
    if condition not in CONDITIONS:
        raise ValueError(f"unknown condition: {condition}")
    return f"[{condition}]\nRewrite the following discharge summary at a 6th grade reading level.\n\n{discharge_summary}"
