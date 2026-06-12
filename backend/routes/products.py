from flask import Blueprint, request, jsonify
from app import db
from database.models import Product, Rating

products_bp = Blueprint('products', __name__)

@products_bp.route('/', methods=['GET'])
def get_all_products():
    """
    Get all products with pagination
    """
    try:
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 20))
        category = request.args.get('category')
        
        query = Product.query
        if category:
            query = query.filter_by(category=category)
        
        products = query.paginate(page=page, per_page=per_page)
        
        return jsonify({
            'products': [
                {
                    'product_id': p.product_id,
                    'name': p.name,
                    'price': p.price,
                    'category': p.category,
                    'stock': p.stock
                } for p in products.items
            ],
            'total': products.total,
            'pages': products.pages,
            'current_page': page
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@products_bp.route('/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """
    Get product details
    """
    try:
        product = Product.query.get(product_id)
        if not product:
            return jsonify({'error': 'Product not found'}), 404
        
        # Get average rating
        avg_rating = db.session.query(db.func.avg(Rating.rating)).filter(
            Rating.product_id == product_id
        ).scalar() or 0
        
        return jsonify({
            'product_id': product.product_id,
            'name': product.name,
            'description': product.description,
            'category': product.category,
            'price': product.price,
            'image_url': product.image_url,
            'stock': product.stock,
            'average_rating': float(avg_rating),
            'created_at': product.created_at.isoformat()
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
