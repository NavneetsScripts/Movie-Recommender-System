import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json
import pickle
import os

class MovieRecommendationEngine:
    def __init__(self, data_file='movies_dataset.csv'):
        self.data_file = data_file
        self.df = None
        self.tfidf_matrix = None
        self.tfidf_vectorizer = None
        self.similarity_matrix = None
        
    def load_data(self):
        """Load movie data from CSV file"""
        if os.path.exists(self.data_file):
            self.df = pd.read_csv(self.data_file)
            print(f"Loaded {len(self.df)} movies from {self.data_file}")
        else:
            raise FileNotFoundError(f"Data file {self.data_file} not found. Please run data_collector.py first.")
    
    def preprocess_data(self):
        """Preprocess the data for recommendation"""
        if self.df is None:
            self.load_data()
        
        # Clean and prepare text features
        self.df['combined_features'] = self.df['combined_features'].fillna('')
        
        # Convert lists to strings for genres, keywords, cast, crew
        self.df['genres_str'] = self.df['genres'].apply(
            lambda x: ' '.join(eval(x)) if isinstance(x, str) and x.startswith('[') else str(x)
        )
        self.df['keywords_str'] = self.df['keywords'].apply(
            lambda x: ' '.join(eval(x)) if isinstance(x, str) and x.startswith('[') else str(x)
        )
        self.df['cast_str'] = self.df['cast'].apply(
            lambda x: ' '.join(eval(x)) if isinstance(x, str) and x.startswith('[') else str(x)
        )
        self.df['crew_str'] = self.df['crew'].apply(
            lambda x: ' '.join(eval(x)) if isinstance(x, str) and x.startswith('[') else str(x)
        )
        
        # Create enhanced combined features
        self.df['enhanced_features'] = (
            self.df['overview'].fillna('') + ' ' +
            self.df['genres_str'].fillna('') + ' ' +
            self.df['keywords_str'].fillna('') + ' ' +
            self.df['cast_str'].fillna('') + ' ' +
            self.df['crew_str'].fillna('')
        )
        
        print("Data preprocessing completed")
    
    def build_recommendation_model(self):
        """Build the TF-IDF based recommendation model"""
        if self.df is None:
            self.preprocess_data()
        
        # Initialize TF-IDF vectorizer
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=5000,
            stop_words='english',
            ngram_range=(1, 2),
            min_df=2,
            max_df=0.8
        )
        
        # Fit and transform the text data
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(self.df['enhanced_features'])
        
        # Calculate cosine similarity matrix
        self.similarity_matrix = cosine_similarity(self.tfidf_matrix)
        
        print(f"Recommendation model built with {self.tfidf_matrix.shape[0]} movies and {self.tfidf_matrix.shape[1]} features")
    
    def get_recommendations(self, movie_title, top_n=10):
        """Get movie recommendations based on content similarity"""
        if self.similarity_matrix is None:
            self.build_recommendation_model()
        
        # Find the movie index
        movie_indices = self.df[self.df['title'].str.contains(movie_title, case=False, na=False)].index
        
        if len(movie_indices) == 0:
            return None, f"No movie found with title containing '{movie_title}'"
        
        # Use the first match
        movie_idx = movie_indices[0]
        movie_title_found = self.df.iloc[movie_idx]['title']
        
        # Get similarity scores
        similarity_scores = list(enumerate(self.similarity_matrix[movie_idx]))
        
        # Sort by similarity score
        similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
        
        # Get top recommendations (excluding the movie itself)
        top_recommendations = similarity_scores[1:top_n+1]
        
        # Prepare recommendation results
        recommendations = []
        for idx, score in top_recommendations:
            movie_data = self.df.iloc[idx]
            recommendations.append({
                'title': movie_data['title'],
                'overview': movie_data['overview'],
                'genres': movie_data['genres_str'],
                'vote_average': movie_data['vote_average'],
                'release_date': movie_data['release_date'],
                'similarity_score': float(score),
                'poster_path': movie_data['poster_path']
            })
        
        return recommendations, movie_title_found
    
    def get_movie_by_id(self, movie_id):
        """Get movie details by ID"""
        if self.df is None:
            self.load_data()
        
        movie = self.df[self.df['id'] == movie_id]
        if len(movie) == 0:
            return None
        
        movie_data = movie.iloc[0]
        return {
            'id': movie_data['id'],
            'title': movie_data['title'],
            'overview': movie_data['overview'],
            'genres': movie_data['genres_str'],
            'keywords': movie_data['keywords_str'],
            'cast': movie_data['cast_str'],
            'crew': movie_data['crew_str'],
            'vote_average': movie_data['vote_average'],
            'vote_count': movie_data['vote_count'],
            'release_date': movie_data['release_date'],
            'runtime': movie_data['runtime'],
            'popularity': movie_data['popularity'],
            'poster_path': movie_data['poster_path'],
            'backdrop_path': movie_data['backdrop_path']
        }
    
    def get_all_movies(self, limit=None):
        """Get all movies with basic information"""
        if self.df is None:
            self.load_data()
        
        movies = self.df[['id', 'title', 'overview', 'genres_str', 'vote_average', 'release_date', 'poster_path']].copy()
        
        if limit:
            movies = movies.head(limit)
        
        return movies.to_dict('records')
    
    def search_movies(self, query, limit=20):
        """Search movies by title"""
        if self.df is None:
            self.load_data()
        
        # Case-insensitive search
        mask = self.df['title'].str.contains(query, case=False, na=False)
        results = self.df[mask][['id', 'title', 'overview', 'genres_str', 'vote_average', 'release_date', 'poster_path']]
        
        if limit:
            results = results.head(limit)
        
        return results.to_dict('records')
    
    def save_model(self, model_file='recommendation_model.pkl'):
        """Save the trained model"""
        model_data = {
            'tfidf_vectorizer': self.tfidf_vectorizer,
            'tfidf_matrix': self.tfidf_matrix,
            'similarity_matrix': self.similarity_matrix,
            'df': self.df
        }
        
        with open(model_file, 'wb') as f:
            pickle.dump(model_data, f)
        
        print(f"Model saved to {model_file}")
    
    def load_model(self, model_file='recommendation_model.pkl'):
        """Load a pre-trained model"""
        if os.path.exists(model_file):
            with open(model_file, 'rb') as f:
                model_data = pickle.load(f)
            
            self.tfidf_vectorizer = model_data['tfidf_vectorizer']
            self.tfidf_matrix = model_data['tfidf_matrix']
            self.similarity_matrix = model_data['similarity_matrix']
            self.df = model_data['df']
            
            print(f"Model loaded from {model_file}")
            return True
        else:
            print(f"Model file {model_file} not found")
            return False

def main():
    """Train and save the recommendation model"""
    engine = MovieRecommendationEngine()
    
    # Load and preprocess data
    engine.load_data()
    engine.preprocess_data()
    
    # Build model
    engine.build_recommendation_model()
    
    # Save model
    engine.save_model()
    
    # Test recommendations
    print("\nTesting recommendations:")
    recommendations, found_title = engine.get_recommendations("Batman Begins", top_n=5)
    
    if recommendations:
        print(f"\nRecommendations for '{found_title}':")
        for i, rec in enumerate(recommendations, 1):
            print(f"{i}. {rec['title']} (Similarity: {rec['similarity_score']:.3f})")
            print(f"   Genres: {rec['genres']}")
            print(f"   Rating: {rec['vote_average']}/10")
            print()

if __name__ == "__main__":
    main()
