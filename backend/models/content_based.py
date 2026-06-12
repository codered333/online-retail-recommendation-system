import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class ContentBasedFiltering:
    """Content-Based recommendation engine"""
    
    def __init__(self):
        self.product_features = None
        self.tfidf_vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
        self.product_descriptions_tfidf = None
        self.product_id_mapping = {}
    
    def build_product_features(self, products_df):
        """
        Build product feature matrix from product data
        products_df: DataFrame with columns [product_id, name, description, category, price]
        """
        # Vectorize product descriptions
        descriptions = products_df['description'].fillna('')
        self.product_descriptions_tfidf = self.tfidf_vectorizer.fit_transform(descriptions)
        
        # Normalize price
        price_normalized = (products_df['price'] - products_df['price'].min()) / \
                          (products_df['price'].max() - products_df['price'].min())
        
        # Encode categories
        categories = pd.get_dummies(products_df['category'], prefix='cat')
        
        # Combine features
        self.product_features = np.hstack([
            self.product_descriptions_tfidf.toarray(),
            price_normalized.values.reshape(-1, 1),
            categories.values
        ])
        
        # Create ID mapping
        self.product_id_mapping = {pid: idx for idx, pid in enumerate(products_df['product_id'])}
        
        return self.product_features
    
    def get_similar_products(self, product_id, n_recommendations=10):
        """
        Get products similar to the given product
        """
        if self.product_features is None:
            raise ValueError("Product features not built. Call build_product_features first.")
        
        product_idx = self.product_id_mapping.get(product_id)
        if product_idx is None:
            return []
        
        # Compute similarity
        similarities = cosine_similarity([self.product_features[product_idx]], self.product_features)[0]
        
        # Get top similar products (excluding itself)
        similar_indices = np.argsort(similarities)[::-1][1:n_recommendations+1]
        similar_products = [
            (list(self.product_id_mapping.keys())[idx], similarities[idx])
            for idx in similar_indices if similarities[idx] > 0
        ]
        
        return similar_products
    
    def get_user_preference_vector(self, user_ratings_df):
        """
        Build user preference vector from their ratings
        user_ratings_df: DataFrame with columns [product_id, rating]
        """
        preference_vector = np.zeros(self.product_features.shape[1])
        
        total_rating = 0
        for _, row in user_ratings_df.iterrows():
            product_id = row['product_id']
            rating = row['rating']
            
            product_idx = self.product_id_mapping.get(product_id)
            if product_idx is not None:
                preference_vector += self.product_features[product_idx] * rating
                total_rating += rating
        
        if total_rating > 0:
            preference_vector /= total_rating
        
        return preference_vector
    
    def recommend_by_user_preference(self, user_preference_vector, n_recommendations=10, exclude_products=None):
        """
        Get recommendations based on user preference vector
        """
        if exclude_products is None:
            exclude_products = set()
        
        # Compute similarity with all products
        similarities = cosine_similarity([user_preference_vector], self.product_features)[0]
        
        # Sort by similarity
        indices = np.argsort(similarities)[::-1]
        
        recommendations = []
        for idx in indices:
            product_id = list(self.product_id_mapping.keys())[idx]
            if product_id not in exclude_products and similarities[idx] > 0:
                recommendations.append((product_id, similarities[idx]))
                if len(recommendations) == n_recommendations:
                    break
        
        return recommendations
