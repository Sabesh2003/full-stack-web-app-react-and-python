from flask import Blueprint, jsonify

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    return jsonify({
        "message": "Flask backend is running successfully"
    }), 200


@bp.route("/api/hello")
def hello():
    return jsonify({
        "message": "Hello World!"
    }), 200


@bp.route("/api/health")
def health():
    return jsonify({
        "status": "healthy",
        "message": "Backend is running successfully"
    }), 200
