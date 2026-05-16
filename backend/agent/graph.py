from langgraph.graph import StateGraph, END
from agent.state import AgentState

from agent.nodes import (
    parse_job_description_node,
    retrieve_candidates_node,
    rank_candidates_node,
    generate_report_node
)

workflow = StateGraph(AgentState)

workflow.add_node(
    "parse_jd",
    parse_job_description_node
)

workflow.add_node(
    "retrieve_candidates",
    retrieve_candidates_node
)

workflow.add_node(
    "rank_candidates",
    rank_candidates_node
)

workflow.add_node(
    "generate_report",
    generate_report_node
)

workflow.set_entry_point("parse_jd")

workflow.add_edge(
    "parse_jd",
    "retrieve_candidates"
)

workflow.add_edge(
    "retrieve_candidates",
    "rank_candidates"
)

workflow.add_edge(
    "rank_candidates",
    "generate_report"
)

workflow.add_edge(
    "generate_report",
    END
)

app = workflow.compile()