# agents/video_finder.py
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import json
import googleapiclient.discovery
import os

# Initialize the YouTube API client
def get_youtube_client():
    api_service_name = "youtube"
    api_version = "v3"
    api_key = os.environ.get("YOUTUBE_API_KEY")
    
    if not api_key:
        raise ValueError("YOUTUBE_API_KEY environment variable is not set")
    
    return googleapiclient.discovery.build(
        api_service_name, api_version, developerKey=api_key)

def search_youtube_trailer(movie_title):
    """Search YouTube for a movie trailer and return the first result URL."""
    try:
        youtube = get_youtube_client()
        
        # Perform the search
        search_query = f"{movie_title} official trailer"
        request = youtube.search().list(
            part="snippet",
            maxResults=1,
            q=search_query,
            type="video"
        )
        response = request.execute()
        
        # Extract video ID from the first result
        if response.get("items"):
            video_id = response["items"][0]["id"]["videoId"]
            video_url = f"https://www.youtube.com/watch?v={video_id}"
            return video_url
        else:
            return None
    except Exception as e:
        print(f"Error searching YouTube: {e}")
        return None

llm = ChatOpenAI(temperature=0.1)

prompt = PromptTemplate(
    input_variables=["movie_json", "trailer_url"],
    template="""
You are **The Video Finder**, an agent that provides movie trailer links.

Return ONLY this JSON:

{{
  "trailer_url": "{trailer_url}"
}}

Movie:
{movie_json}
"""
)

# Function to create the chain
def create_video_finder_chain():
    def _find_trailer(inputs):
        movie_data = json.loads(inputs["movie_json"])
        movie_title = movie_data.get("title", "")
        
        # Search for the trailer on YouTube
        trailer_url = search_youtube_trailer(movie_title)
        
        # If no trailer found, return a placeholder message
        if not trailer_url:
            trailer_url = "No trailer found"
        
        # Format the prompt with the trailer URL
        formatted_prompt = prompt.format(
            movie_json=inputs["movie_json"],
            trailer_url=trailer_url
        )
        
        # Process with LLM
        result = llm.invoke(formatted_prompt)
        return StrOutputParser().invoke(result)
    
    # Return a function that processes inputs
    return _find_trailer

# Create the chain
video_finder_chain = create_video_finder_chain()