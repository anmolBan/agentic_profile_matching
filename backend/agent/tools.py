import json
from openai import OpenAI
from rag.retrieval import retrieve_candidates

from dotenv import load_dotenv
load_dotenv()

client = OpenAI()


def extract_requirements(jd: str):

    prompt = f"""
    Extract the following from the job description:

    1. Required skills
    2. Nice-to-have skills
    3. Years of experience
    4. Education
    5. Role title

    Return JSON only.

    Job Description:
    {jd}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except:
        return {
            "raw": content
        }


def rank_candidates(candidates, requirements):

    ranked = []

    for candidate in candidates:

        prompt = f"""
        Evaluate the resume against the job requirements.

        Requirements:
        {requirements}

        Resume:
        {candidate['resume']}

        Return:
        - Match Score out of 100
        - Strengths
        - Weaknesses
        - Hiring Recommendation
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        ranked.append({
            "candidate": candidate,
            "analysis": response.choices[0].message.content
        })

    return response.choices[0].message.content


def compare_candidates(candidate_list):

    combined = "\n\n".join([
        c["analysis"] for c in candidate_list
    ])

    prompt = f"""
    Compare these candidates side by side.

    Include:
    - Technical skills
    - Experience
    - Communication
    - Overall ranking
    - Final recommendation

    Candidates:
    {combined}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content