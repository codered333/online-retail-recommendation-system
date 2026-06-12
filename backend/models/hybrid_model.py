from collaborative_filtering import CollaborativeFiltering
from content_based import ContentBasedFiltering

class HybridRecommendationModel:
    """Hybrid recommendation system combining CF and CB"""
    
    def __init__(self, cf_weight=0.6, cb_weight=0.4):
        self.cf_model = CollaborativeFiltering()
        self.cb_model = ContentBasedFiltering()
        self.cf_weight = cf_weight
        self.cb_weight = cb_weight
    
    def train(self, ratings_df, products_df):
        """
        Train both CF and CB models
        """
        # Train collaborative filtering
        self.cf_model.build_user_item_matrix(ratings_df)
        self.cf_model.compute_user_similarity()
        self.cf_model.compute_item_similarity()
        
        # Train content-based
        self.cb_model.build_product_features(products_df)
    
    def get_recommendations(self, user_id, n_recommendations=10, method='hybrid'):
        """
        Get hybrid recommendations
        method: 'cf_only', 'cb_only', or 'hybrid'
        """
        if method == 'cf_only':
            return self.cf_model.user_based_recommendations(user_id, n_recommendations)
        
        elif method == 'cb_only':
            # Get user preference vector from CF model
            user_ratings = self._get_user_ratings(user_id)
            if user_ratings.empty:
                return []
            preference_vector = self.cb_model.get_user_preference_vector(user_ratings)
            rated_products = set(user_ratings['product_id'].values)
            return self.cb_model.recommend_by_user_preference(
                preference_vector, n_recommendations, exclude_products=rated_products
            )
        
        else:  # hybrid
            cf_recs = self.cf_model.user_based_recommendations(user_id, n_recommendations * 2)
            
            user_ratings = self._get_user_ratings(user_id)
            if not user_ratings.empty:
                preference_vector = self.cb_model.get_user_preference_vector(user_ratings)
                rated_products = set(user_ratings['product_id'].values)
                cb_recs = self.cb_model.recommend_by_user_preference(
                    preference_vector, n_recommendations * 2, exclude_products=rated_products
                )
            else:
                cb_recs = []
            
            # Combine recommendations
            combined = {}
            for product_id, score in cf_recs:
                combined[product_id] = self.cf_weight * score
            for product_id, score in cb_recs:
                if product_id in combined:
                    combined[product_id] += self.cb_weight * score
                else:
                    combined[product_id] = self.cb_weight * score
            
            # Sort and return top N
            sorted_recs = sorted(combined.items(), key=lambda x: x[1], reverse=True)
            return sorted_recs[:n_recommendations]
    
    def _get_user_ratings(self, user_id):
        """
        Helper method to get user ratings (should be implemented with actual DB query)
        """
        # This should be implemented to fetch from database
        pass
