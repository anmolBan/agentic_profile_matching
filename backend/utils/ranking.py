from openai import OpenAI

client = OpenAI()


def deep_screening(top_candidates):

    final_scores = []

    for candidate in top_candidates:

        prompt = f"""
        Perform deep technical screening.

        Evaluate:
        - Architecture understanding
        - Problem solving
        - Leadership
        - Scalability knowledge
        - Team collaboration

        Resume:
        {candidate}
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

        final_scores.append(
            response.choices[0].message.content
        )

    return final_scores

import re


def extract_score(text):
    match = re.search(r'(\d+)', text)

    if match:
        return int(match.group(1))

    return 0