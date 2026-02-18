from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template("index.html")


# Translation API Route
@app.route('/translate', methods=['POST'])
def translate():
    try:
        data = request.get_json()

        text = data.get('text')
        source = data.get('source')
        target = data.get('target')

        if not text:
            return jsonify({"translatedText": "Please enter text"}), 400

        # Using Google public translate endpoint
        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl={source}&tl={target}&dt=t&q={text}"

        response = requests.get(url)

        if response.status_code != 200:
            return jsonify({"translatedText": "Translation service error"}), 500

        result = response.json()

        translated_text = result[0][0][0]

        return jsonify({"translatedText": translated_text})

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"translatedText": "Internal Server Error"}), 500

# Run Server
if __name__ == '__main__':
    app.run(debug=True)