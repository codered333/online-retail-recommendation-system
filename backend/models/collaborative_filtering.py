import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import TruncatedSVD

class CollaborativeFiltering:
    """Collaborative Filtering recommendation engine"""
    
    def __init__(self, min_common_items=2, n_components=20):
        self.min_common_items = min_common_items
        self.n_components = n_components
        self.user_similarity_matrix = None
        self.item_similarity_matrix = None
        self.user_item_matrix = None
        self.user_id_mapping = {}
        self.product_id_mapping = {}
    
    def build_user_item_matrix(self, ratings_df):
        """
        Build user-item interaction matrix
        ratings_df: DataFrame with columns [user_id, product_id, rating]
        """
        self.user_item_matrix = ratings_df.pivot_table(
            index='user_id',
            columns='product_id',
            values='rating',
            fill_value=0
        )
        
        # Create ID mappings
        self.user_id_mapping = {uid: idx for idx, uid in enumerate(self.user_item_matrix.index)}
        self.product_id_mapping = {pid: idx for idx, pid in enumerate(self.user_item_matrix.columns)}
        
        return self.user_item_matrix
    
    def compute_user_similarity(self):
        """
        Compute user-user similarity matrix using cosine similarity
        """
        if self.user_item_matrix is None:
            raise ValueError("User-item matrix not built. Call build_user_item_matrix first.")
        
        self.user_similarity_matrix = cosine_similarity(self.user_item_matrix)
        return self.user_similarity_matrix
    
    def compute_item_similarity(self):
        """
        Compute item-item similarity matrix using cosine similarity
        """
        if self.user_item_matrix is None:
            raise ValueError("User-item matrix not built. Call build_user_item_matrix first.")
        
        self.item_similarity_matrix = cosine_similarity(self.user_item_matrix.T)
        return self.item_similarity_matrix
    
    def user_based_recommendations(self, user_id, n_recommendations=10, n_similar_users=10):
        """
        Get user-based collaborative filtering recommendations
        """
        if self.user_similarity_matrix is None:
            self.compute_user_similarity()
        
        user_idx = self.user_id_mapping.get(user_id)
        if user_idx is None:
            return []
        
        # Get similar users
        similarities = self.user_similarity_matrix[user_idx]
        similar_user_indices = np.argsort(similarities)[::-1][1:n_similar_users+1]
        
        # Get products rated by similar users
        user_items = set(np.where(self.user_item_matrix.iloc[user_idx] > 0)[0])
        recommendations = {}
        
        for sim_user_idx in similar_user_indices:
            sim_user_items = np.where(self.user_item_matrix.iloc[sim_user_idx] > 0)[0]
            similarity_score = similarities[sim_user_idx]
            
            for item_idx in sim_user_items:
                if item_idx not in user_items:
                    rating = self.user_item_matrix.iloc[sim_user_idx, item_idx]
                    if item_idx not in recommendations:
                        recommendations[item_idx] = []
                    recommendations[item_idx].append(rating * similarity_score)
        
        # Score recommendations
        scored_recommendations = [
            (item_idx, np.mean(scores))
            for item_idx, scores in recommendations.items()
        ]
        
        # Sort and return top N
        scored_recommendations.sort(key=lambda x: x[1], reverse=True)
        top_items = scored_recommendations[:n_recommendations]
        
        # Map back to product IDs
        product_ids = [list(self.product_id_mapping.keys())[item_idx] for item_idx, _ in top_items]
        scores = [score for _, score in top_items]
        
        return list(zip(product_ids, scores))
    
    def item_based_recommendations(self, user_id, n_recommendations=10):
        """
        Get item-based collaborative filtering recommendations
        """
        if self.item_similarity_matrix is None:
            self.compute_item_similarity()
        
        user_idx = self.user_id_mapping.get(user_id)
        if user_idx is None:
            return []
        
        # Get items rated by user
        user_items = np.where(self.user_item_matrix.iloc[user_idx] > 0)[0]
        user_ratings = self.user_item_matrix.iloc[user_idx, user_items].values
        
        recommendations = {}
        
        for item_idx, rating in zip(user_items, user_ratings):
            # Get similar items
            similarities = self.item_similarity_matrix[item_idx]
            similar_item_indices = np.argsort(similarities)[::-1][1:]
            
            for sim_item_idx in similar_item_indices:
                if self.user_item_matrix.iloc[user_idx, sim_item_idx] == 0:
                    if sim_item_idx not in recommendations:
                        recommendations[sim_item_idx] = []
                    recommendations[sim_item_idx].append(rating * similarities[sim_item_idx])
        
        # Score recommendations
        scored_recommendations = [
            (item_idx, np.mean(scores))
            for item_idx, scores in recommendations.items()
        ]
        
        scored_recommendations.sort(key=lambda x: x[1], reverse=True)
        top_items = scored_recommendations[:n_recommendations]
        
        # Map back to product IDs
        product_ids = [list(self.product_id_mapping.keys())[item_idx] for item_idx, _ in top_items]
        scores = [score for _, score in top_items]
        
        return list(zip(product_ids, scores))
