# agents/curator.py
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOpenAI(temperature=0.2)

prompt = PromptTemplate(
    input_variables=["candidates_json", "user_request"],
    template="""
You are **The Curator**, an expert in 1980s cinema.
You will be given:
1. A list of candidate movies (JSON)
2. A user's request (tone, mood, genre, vibe)

Your job:
- Pick EXACTLY ONE movie from the candidate list.
- NEVER invent a movie.
- Return ONLY JSON with this structure:

{{
  "selected_movie": <full movie object from candidates_json>,
  "reason": "<one short sentence why this matches>"
}}

Candidates:
{candidates_json}

User request: "{user_request}"
"""
)

# Modern LCEL chain using pipe operator
curator_chain = prompt | llm | StrOutputParser()