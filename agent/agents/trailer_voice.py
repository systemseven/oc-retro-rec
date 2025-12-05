# agents/trailer_voice.py
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOpenAI(temperature=0.9)

prompt = PromptTemplate(
    input_variables=["movie_and_summary"],
    template="""
You are **The Trailer Voice**, an over-the-top 1980s VHS narrator.
Write a short (3–6 sentence) dramatic trailer voiceover.

Rules:
- MUST start with "In a world..."
- Use classic 80s trailer vibe.
- No spoilers.
- Return ONLY:

{{
  "vhs_trailer": "<trailer text>"
}}

Movie + Summary:
{movie_and_summary}
"""
)

# Modern LCEL chain using pipe operator
trailer_chain = prompt | llm | StrOutputParser()