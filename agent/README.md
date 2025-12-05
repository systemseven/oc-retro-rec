# 80s Movie Matcher

A movie recommendation system that suggests movies from the 1980s based on user preferences.

## Environment Variables

Make sure to set up the following environment variables in your .env file:
- OPENAI_API_KEY - Required for the language model functionality
- YOUTUBE_API_KEY - Required for searching and retrieving movie trailers

These environment variables are essential for the application to function properly. You can find an example configuration in the .env.example file.

## Running the Application

### CLI Mode

Run the application in command-line interface mode:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the CLI app
python app.py
```

The CLI app will prompt you to describe your movie mood or vibe, and then recommend a suitable 80s movie.

### API Mode

Run the application as a REST API for UI consumption:

```bash
# Install dependencies
pip install -r requirements.txt

# Start the API server
python api.py
```

The API will be available at http://localhost:5050

## API Usage

The API has a single endpoint:

### POST /recommend

Recommends a movie based on the user's request.

**Request Format:**
```json
{
  "request": "Your movie mood or vibe description"
}
```

**Example Request:**
```bash
curl -X POST \
  http://your-api-url/recommend \
  -H 'Content-Type: application/json' \
  -d '{"request": "I want something with aliens and adventure"}'
```

**Response Format:**
```json
{
  "movie": {
    "title": "Movie Title",
    "year": 1980,
    "main_actors": ["Actor 1", "Actor 2"],
    "imdb_link": "https://www.imdb.com/...",
    "summary": "Original movie summary",
    "cover_art": "https://m.media-amazon.com/..."
  },
  "reason": "Why this movie was selected for you",
  "short_summary": "A modern summary of the movie",
  "vhs_trailer": "An 80s VHS-style trailer narration"
}
```

## Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the API locally:
```bash
python api.py
```

The API will be available at http://localhost:5000

## Deployment on Railway

This project is configured for deployment on Railway:

1. Create a new project on Railway
2. Connect your GitHub repository
3. Railway will automatically detect the Procfile and deploy the application
4. Set up any required environment variables in the Railway dashboard

