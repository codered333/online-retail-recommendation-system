import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler

class DataPreprocessor:
    """Data preprocessing utilities"""
    
    @staticmethod
    def load_dataset(filepath):
        """
        Load CSV dataset
        """
        try:
            df = pd.read_csv(filepath)
            print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
            return df
        except Exception as e:
            print(f"Error loading dataset: {e}")
            return None
    
    @staticmethod
    def clean_data(df):
        """
        Clean data by removing duplicates and handling missing values
        """
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Handle missing values
        df = df.dropna(subset=['user_id', 'product_id'])  # Remove rows with missing IDs
        df = df.fillna({'rating': df['rating'].median()})
        df = df.fillna('')  # Fill text columns with empty string
        
        print(f"Data cleaned: {df.shape[0]} rows remaining")
        return df
    
    @staticmethod
    def normalize_ratings(df, column='rating', scale=(1, 5)):
        """
        Normalize ratings to a specific scale
        """
        scaler = MinMaxScaler(feature_range=scale)
        df[column] = scaler.fit_transform(df[[column]])
        return df
    
    @staticmethod
    def filter_by_interactions(df, min_user_interactions=2, min_product_interactions=2):
        """
        Filter users and products with minimum interactions
        """
        # Filter users
        user_counts = df.groupby('user_id').size()
        active_users = user_counts[user_counts >= min_user_interactions].index
        df = df[df['user_id'].isin(active_users)]
        
        # Filter products
        product_counts = df.groupby('product_id').size()
        popular_products = product_counts[product_counts >= min_product_interactions].index
        df = df[df['product_id'].isin(popular_products)]
        
        print(f"After filtering: {df.shape[0]} interactions, "
              f"{df['user_id'].nunique()} users, {df['product_id'].nunique()} products")
        return df
    
    @staticmethod
    def create_user_product_matrix(df):
        """
        Create user-product interaction matrix
        """
        matrix = df.pivot_table(
            index='user_id',
            columns='product_id',
            values='rating',
            fill_value=0
        )
        print(f"User-Product matrix created: {matrix.shape}")
        return matrix
