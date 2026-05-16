from agent.tools import (
    extract_requirements,
    rank_candidates,
    compare_candidates
)

from rag.retrieval import retrieve_candidates


def parse_job_description_node(state):

    requirements = extract_requirements(
        state["job_description"]
    )

    state["extracted_requirements"] = requirements

    return state


def retrieve_candidates_node(state):

    candidates = retrieve_candidates(
        state["job_description"],
        top_k=10
    )

    state["retrieved_candidates"] = candidates

    return state


def rank_candidates_node(state):

    ranked = rank_candidates(
        state["retrieved_candidates"],
        state["extracted_requirements"]
    )

    state["ranked_candidates"] = ranked

    return state


def generate_report_node(state):

    report = compare_candidates(
        state["ranked_candidates"]
    )

    state["final_report"] = report

    return state