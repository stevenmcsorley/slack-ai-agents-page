#!/usr/bin/env python3
"""
Analyze historical PR reviews to learn team preferences.
"""

import json
from collections import defaultdict
from typing import List, Dict
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

class ReviewHistoryAnalyzer:
    def __init__(self, repo_name: str):
        self.repo_name = repo_name
        self.patterns = defaultdict(list)
        
    def load_historical_reviews(self, limit: int = 100) -> List[Dict]:
        """Load historical PR reviews from GitHub API."""
        # This would connect to GitHub API
        # For now, return mock data
        mock_reviews = [
            {
                'id': 1,
                'body': 'Consider adding error handling for edge cases',
                'author': 'alice',
                'created_at': '2024-01-15T10:30:00Z'
            },
            {
                'id': 2,
                'body': 'Function is too long, consider breaking it down',
                'author': 'bob',
                'created_at': '2024-01-16T14:20:00Z'
            },
            {
                'id': 3,
                'body': 'Missing docstrings for new functions',
                'author': 'alice',
                'created_at': '2024-01-17T09:15:00Z'
            },
            {
                'id': 4,
                'body': 'Consider adding unit tests for this logic',
                'author': 'charlie',
                'created_at': '2024-01-18T16:45:00Z'
            },
            {
                'id': 5,
                'body': 'Variable names could be more descriptive',
                'author': 'alice',
                'created_at': '2024-01-19T11:10:00Z'
            }
        ]
        return mock_reviews[:limit]
    
    def extract_patterns(self, reviews: List[Dict]) -> Dict:
        """Extract common review patterns and team preferences."""
        # Analyze comment frequencies
        comment_texts = [r.get('body', '') for r in reviews if r.get('body')]
        
        if len(comment_texts) > 3:
            # Use TF-IDF to find common topics
            vectorizer = TfidfVectorizer(max_features=50, stop_words='english')
            tfidf_matrix = vectorizer.fit_transform(comment_texts)
            
            # Cluster similar comments
            n_clusters = min(3, len(comment_texts))
            kmeans = KMeans(n_clusters=n_clusters, random_state=42)
            clusters = kmeans.fit_predict(tfidf_matrix)
            
            # Extract cluster centroids as common themes
            common_themes = []
            for i in range(kmeans.n_clusters):
                centroid = kmeans.cluster_centers_[i]
                top_indices = centroid.argsort[-3:][::-1]
                top_terms = [vectorizer.get_feature_names_out[idx] for idx in top_indices]
                common_themes.append({
                    'theme': ' '.join(top_terms),
                    'count': np.sum(clusters == i)
                })
            
            return {
                'common_themes': common_themes,
                'total_reviews_analyzed': len(reviews)
            }
        
        return {'common_themes': [], 'total_reviews_analyzed': len(reviews)}
    
    def generate_team_profile(self) -> Dict:
        """Generate a team code review profile."""
        reviews = self.load_historical_reviews(limit=50)
        patterns = self.extract_patterns(reviews)
        
        profile = {
            'repo': self.repo_name,
            'patterns': patterns,
            'common_feedback_categories': [
                'code_style',
                'architecture',
                'testing',
                'documentation',
                'performance'
            ],
            'preferred_patterns': {
                'error_handling': 'specific_exceptions',
                'function_length': '< 50_lines',
                'docstrings': 'google_style',
                'imports': 'grouped_stdlib_first'
            }
        }
        
        return profile

# Usage example
if __name__ == '__main__':
    analyzer = ReviewHistoryAnalyzer("owner/repo")
    team_profile = analyzer.generate_team_profile
    print(json.dumps(team_profile, indent=2))