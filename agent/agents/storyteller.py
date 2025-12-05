# agents/storyteller.py
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOpenAI(temperature=0.5)

prompt = PromptTemplate(
    input_variables=["movie_json"],
    template="""
You are **The Storyteller**.
Rewrite the movie summary in a modern, engaging style.

Rules:
- Max 120 words.
- No spoilers.
- Keep it energetic.
- Return ONLY:

{{
  "short_summary": "<rewritten summary>"
}}

Movie:
{movie_json}
"""
)

# Modern LCEL chain using pipe operator
storyteller_chain = prompt | llm | StrOutputParser()