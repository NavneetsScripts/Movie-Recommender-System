# Movie Recommendation Engine

A content-based movie recommendation system that uses machine learning to suggest movies based on content similarity.

## Features

- Content-based recommendation using TF-IDF and cosine similarity
- Real-time movie recommendations
- Interactive web interface
- Deployed on Heroku for public access

## Setup

1. Install dependencies:
`ash
pip install -r requirements.txt
`

2. Set up TMDB API key:
`ash
export TMDB_API_KEY=your_api_key_here
`

3. Run the application:
`ash
python app.py
`

## API Endpoints

- GET / - Main web interface
- POST /recommend - Get movie recommendations
- GET /api/movies - Get all movies
- GET /api/movie/<movie_id> - Get specific movie details

## Deployment

The app is configured for Heroku deployment with the included Procfile.
