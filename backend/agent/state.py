from typing import TypedDict, List, Dict, Any

class AgentState(TypedDict):
    conversation_history: List[str]
    job_description: str
    extracted_requirements: Dict[str, Any]
    retrieved_candidates: List[Dict]
    ranked_candidates: List[Dict]
    comparison_report: str
    feedback: str
    final_report: str