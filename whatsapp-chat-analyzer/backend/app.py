from flask import Flask, request, jsonify
from flask_cors import CORS
from chat_parser import parse_chat
from analyzer import analyze_chat
from sentiment import get_sentiment_summary

app = Flask(__name__)
CORS(app)  # <-- enable CORS so frontend can access backend

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "Empty file name"}), 400

    try:
        content = file.read().decode('utf-8')
        messages = parse_chat(content)

        # Group messages per user
        per_user_msgs = {}
        for msg in messages:
            per_user_msgs.setdefault(msg['sender'], []).append(msg)

        overall_stats = analyze_chat(messages)
        overall_sentiment = get_sentiment_summary(messages)

        # Per user stats
        per_user = {}
        for user, msgs in per_user_msgs.items():
            stats = analyze_chat(msgs)
            senti = get_sentiment_summary(msgs)
            per_user[user] = {**stats, "sentiment": senti}

        return jsonify({
            **overall_stats,
            "sentiment": overall_sentiment,
            "per_user": per_user
        })

    except Exception as e:
        print(f"[ERROR] {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
