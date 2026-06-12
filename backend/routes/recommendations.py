from flask import Blueprint, request, jsonify
from app import db
from database.models import User, Product, Rating

recommendations_bp = Blueprint('recommendations', __name__)

@recommendations_bp.route('/<int:user_id>', methods=['GET'])
def get_recommendations(user_id):
    """
    Get personalized recommendations for a user
    Query params:
    - method: 'cf', 'cb', 'hybrid' (default: hybrid)
    - count: number of recommendations (default: 10)
    """
    try:
        method = request.args.get('method', 'hybrid')
        count = int(request.args.get('count', 10))
        
        # Check if user exists
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Get recommendations (implement based on chosen method)
        recommendations = [
            {'product_id': 1, 'name': 'Product 1', 'score': 0.95},
            {'product_id': 2, 'name': 'Product 2', 'score': 0.87},
        ]
        
        return jsonify({
            'user_id': user_id,
            'method': method,
            'recommendations': recommendations
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@recommendations_bp.route('/similar-products/<int:product_id>', methods=['GET'])
def get_similar_products(product_id):
    """
    Get products similar to the given product
    """
    try:
        product = Product.query.get(product_id)
        if not product:
            return jsonify({'error': 'Product not found'}), 404
        
        similar_products = [
            {'product_id': 2, 'name': 'Similar Product', 'similarity': 0.92}
        ]
        
        return jsonify({
            'product_id': product_id,
            'similar_products': similar_products
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
