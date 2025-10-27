from flask import Flask, render_template, request, jsonify
import os
from recommendation_engine import MovieRecommendationEngine
import json

app = Flask(__name__)

# Initialize recommendation engine
recommendation_engine = None

def initialize_engine():
    """Initialize the recommendation engine"""
    global recommendation_engine
    try:
        recommendation_engine = MovieRecommendationEngine()
        
        # Try to load pre-trained model first
        if not recommendation_engine.load_model():
            # If no model exists, build it from scratch
            recommendation_engine.load_data()
            recommendation_engine.preprocess_data()
            recommendation_engine.build_recommendation_model()
            recommendation_engine.save_model()
        
        print("Recommendation engine initialized successfully")
        return True
    except Exception as e:
        print(f"Error initializing recommendation engine: {e}")
        return False

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    """Get movie recommendations"""
    try:
        data = request.get_json()
        movie_title = data.get('movie_title', '').strip()
        top_n = data.get('top_n', 10)
        
        if not movie_title:
            return jsonify({'error': 'Movie title is required'}), 400
        
        if not recommendation_engine:
            return jsonify({'error': 'Recommendation engine not initialized'}), 500
        
        recommendations, found_title = recommendation_engine.get_recommendations(movie_title, top_n)
        
        if recommendations is None:
            return jsonify({'error': f"No movie found with title containing '{movie_title}'"}), 404
        
        return jsonify({
            'found_title': found_title,
            'recommendations': recommendations,
            'count': len(recommendations)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/movies')
def get_movies():
    """Get all movies"""
    try:
        limit = request.args.get('limit', type=int)
        
        if not recommendation_engine:
            return jsonify({'error': 'Recommendation engine not initialized'}), 500
        
        movies = recommendation_engine.get_all_movies(limit=limit)
        
        return jsonify({
            'movies': movies,
            'count': len(movies)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/movie/<int:movie_id>')
def get_movie(movie_id):
    """Get specific movie details"""
    try:
        if not recommendation_engine:
            return jsonify({'error': 'Recommendation engine not initialized'}), 500
        
        movie = recommendation_engine.get_movie_by_id(movie_id)
        
        if movie is None:
            return jsonify({'error': 'Movie not found'}), 404
        
        return jsonify(movie)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/search')
def search_movies():
    """Search movies by title"""
    try:
        query = request.args.get('q', '').strip()
        limit = request.args.get('limit', 20, type=int)
        
        if not query:
            return jsonify({'error': 'Search query is required'}), 400
        
        if not recommendation_engine:
            return jsonify({'error': 'Recommendation engine not initialized'}), 500
        
        movies = recommendation_engine.search_movies(query, limit=limit)
        
        return jsonify({
            'movies': movies,
            'count': len(movies),
            'query': query
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'engine_initialized': recommendation_engine is not None
    })

if __name__ == '__main__':
    # Initialize the recommendation engine
    if initialize_engine():
        port = int(os.environ.get('PORT', 5000))
        app.run(host='0.0.0.0', port=port, debug=False)
    else:
        print("Failed to initialize recommendation engine. Exiting.")
