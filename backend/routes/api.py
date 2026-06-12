from flask import Blueprint, jsonify

api_bp = Blueprint('api', __name__)

@api_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Online Retail Recommendation System is running'
    }), 200

@api_bp.route('/version', methods=['GET'])
def get_version():
    """Get API version"""
    return jsonify({
        'version': '1.0.0',
        'api': 'Online Retail Recommendation System API'
    }), 200
