from typing import Any, TypedDict


class AgentState(TypedDict):
    conversation_history: list[str]
    job_description: str
    extracted_requirements: dict[str, Any]
    retrieved_candidates: list[dict]
    ranked_candidates: list[dict]
    comparison_report: str
    feedback: str
    final_report: str
