# tools/movie_db.py
import json
from pathlib import Path

MOVIES = json.loads(Path("data/movies.json").read_text())

def search_movies_text(query: str, max_results: int = 10):
    q = query.lower().strip()
    results = []
    for m in MOVIES:
        if q in m["title"].lower() or q in m["summary"].lower() or any(q in a.lower() for a in m.get("main_actors", [])):
            results.append(m)
    # fallback: loose tag match over summary words
    if not results:
        for m in MOVIES:
            if any(w in m["summary"].lower() for w in q.split()):
                results.append(m)
    return results[:max_results]
