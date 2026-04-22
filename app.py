from flask import Flask, request, jsonify
from flask_cors import CORS
from summarizer import summarize_text

app = Flask(__name__)
CORS(app)

@app.route('/summarize', methods=['POST'])
def summarize():
    data = request.get_json()
    text = data.get('text', '')
    ratio = float(data.get('ratio', 0.3))

    summary, key_sentences = summarize_text(text, ratio)

    return jsonify({
        "summary": summary,
        "key_sentences": key_sentences
    })

if __name__ == '__main__':
    app.run(debug=True)