# chains/main_chain.py
import json
from agents.curator import curator_chain
from agents.storyteller import storyteller_chain
from agents.trailer_voice import trailer_chain
from agents.video_finder import video_finder_chain
from tools.movie_db import search_movies_text

def extract_json(text: str):
    """Extract JSON from LLM output, which may contain extra text."""
    import re
    match = re.search(r'\{.*\}', text, re.S)
    if not match:
        raise ValueError("No JSON found in LLM response.")
    return json.loads(match.group(0))

def run_pipeline(user_request: str):
    # 1. Local dataset search
    candidates = search_movies_text(user_request, max_results=8)

    # 2. Curator selects best movie
    curator_raw = curator_chain.invoke({
        "candidates_json": json.dumps(candidates),
        "user_request": user_request
    })
    curated = extract_json(curator_raw)
    movie = curated["selected_movie"]

    # 3. Storyteller writes modern short summary
    storyteller_raw = storyteller_chain.invoke({
        "movie_json": json.dumps(movie)
    })
    short_summary = extract_json(storyteller_raw)["short_summary"]

    # 4. Trailer Voice writes 80s VHS narration
    trailer_input = json.dumps({"movie": movie, "summary": short_summary})
    trailer_raw = trailer_chain.invoke({
        "movie_and_summary": trailer_input
    })
    vhs_trailer = extract_json(trailer_raw)["vhs_trailer"]

    # 5. Video Finder gets YouTube trailer URL
    video_finder_raw = video_finder_chain({
        "movie_json": json.dumps(movie)
    })
    trailer_url = extract_json(video_finder_raw)["trailer_url"]

    return {
        "movie": movie,
        "reason": curated["reason"],
        "short_summary": short_summary,
        "vhs_trailer": vhs_trailer,
        "trailer_url": trailer_url
    }
