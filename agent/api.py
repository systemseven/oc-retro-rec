from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
load_dotenv()

from chains.main_chain import run_pipeline

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

@app.route('/recommend', methods=['POST'])
def recommend_movie():
    """
    Endpoint to recommend 80s movies based on user request.

    Expects JSON with format: {"request": "your movie mood or vibe"}
    Returns JSON with movie recommendation details.
    """
    if not request.is_json:
        return jsonify({"error": "Request must be JSON"}), 400

    data = request.get_json()

    if 'request' not in data:
        return jsonify({"error": "Missing 'request' field in JSON body"}), 400

    user_request = data['request']

    try:
        result = run_pipeline(user_request)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5050)
