from flask import Blueprint, jsonify
from app.utils import get_sample_data
import logging

main = Blueprint('main', __name__)

@main.route('/')
def home():
    logging.info("Hit / endpoint")
    return jsonify({
        "message": "Simple Flask API is running"
    })

@main.route('/health')
def health():
    logging.info("Health check")
    return jsonify({
        "status": "healthy"
    })

@main.route('/api/data')
def data():
    logging.info("Fetching sample data")
    return jsonify({
        "data": get_sample_data()
    })