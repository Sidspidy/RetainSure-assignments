from flask import Flask, jsonify, request, redirect
from app.models import url_store, click_tracker, URLMapping
from app.utils import generate_short_code, is_valid_url

app = Flask(__name__)

@app.route('/')
def health_check():
    return jsonify({"status": "healthy", "service": "URL Shortener API"})

@app.route('/api/health')
def api_health():
    return jsonify({"status": "ok", "message": "URL Shortener API is running"})

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    long_url = data.get('url')

    if not long_url or not is_valid_url(long_url):
        return jsonify({"error": "Invalid or missing URL"}), 400

    # Generate unique short code
    while True:
        short_code = generate_short_code()
        if short_code not in url_store:
            break

    # Save mapping
    url_map = URLMapping(long_url, short_code)
    url_store[short_code] = url_map

    return jsonify({
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    }), 201

@app.route('/<short_code>', methods=['GET'])
def redirect_to_url(short_code):
    url_map = url_store.get(short_code)
    if not url_map:
        return jsonify({"error": "Short URL not found"}), 404

    url_map.clicks += 1
    return redirect(url_map.original_url)

@app.route('/api/stats/<short_code>', methods=['GET'])
def stats(short_code):
    url_map = url_store.get(short_code)
    if not url_map:
        return jsonify({"error": "Short URL not found"}), 404

    return jsonify(url_map.to_dict())
