from fastapi import FastAPI
from pydantic import BaseModel
from agent.graph import app as graph_app

app = FastAPI()


class JobRequest(BaseModel):
    job_description: str


@app.post("/match")
def match_candidates(request: JobRequest):

    state = {
        "conversation_history": [],
        "job_description": request.job_description,
        "extracted_requirements": {},
        "retrieved_candidates": [],
        "ranked_candidates": [],
        "comparison_report": "",
        "feedback": "",
        "final_report": ""
    }

    result = graph_app.invoke(state)

    return result


class FeedbackRequest(BaseModel):
    job_description: str
    additional_criteria: str


@app.post("/refine")
def refine_candidates(request: FeedbackRequest):

    refined_jd = (
        request.job_description +
        "\nAdditional Criteria:\n" +
        request.additional_criteria
    )

    state = {
        "conversation_history": [],
        "job_description": refined_jd,
        "extracted_requirements": {},
        "retrieved_candidates": [],
        "ranked_candidates": [],
        "comparison_report": "",
        "feedback": request.additional_criteria,
        "final_report": ""
    }

    result = graph_app.invoke(state)

    return result