# app.py

from dotenv import load_dotenv
load_dotenv()

from chains.main_chain import run_pipeline

def main():
    print("🎬 RetroRecs — Your 80s Movie Matcher 🎬")
    user = input("Describe your movie mood or vibe: ")

    print("\nFinding your retro match... 🔍\n")
    result = run_pipeline(user)

    print("=== RETRO RECOMMENDATION ===")
    print(f"🎞️  Movie: {result['movie']['title']}")
    print(f"📌 Reason: {result['reason']}")
    print("\n--- Modern Summary ---")
    print(result["short_summary"])
    print("\n--- VHS Trailer Voice ---")
    print(result["vhs_trailer"])
    print("\nTrailer:", result.get("trailer_url", "N/A"))
    print("IMDb:", result['movie'].get("imdb_link", "N/A"))

if __name__ == "__main__":
    main()
