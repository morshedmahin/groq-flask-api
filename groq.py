
import markdown
from flask import Flask, request, jsonify,render_template_string
from flask_cors import CORS
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv("GROQ_API_KEY.env") 
app = Flask(__name__)
CORS(app)

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY") ,
    base_url="https://api.groq.com/openai/v1",
)

@app.route("/ask", methods=["POST"])
def ask_openai():
    try:
        data = request.json
        prompt = data.get("prompt")

        if not prompt:
            return jsonify({"error": "No prompt provided"}), 400

        response = client.responses.create(
            input=prompt,
            model="openai/gpt-oss-20b",
        )       
        answer = response.output_text
        html_body = markdown.markdown(answer, extensions=['tables'])        
        
        return jsonify({"response": html_body})

    except Exception as e:
        print(f"Error occurred: {e}")
        return jsonify({"error": str(e)}), 500

@app.route("/ask_details", methods=["POST"])
def ask_openai_details():
    try:
        data = request.json
        prompt = data.get("prompt")

        if not prompt:
            return jsonify({"error": "No prompt provided"}), 400

        response = client.responses.create(
            input=prompt,
            model="openai/gpt-oss-20b",
        )
        print(response.output_text)

        answer = response.output_text
        return jsonify({"response": answer})

    except Exception as e:
        print(f"Error occurred: {e}")
        return jsonify({"error": str(e)}), 500


def index():
    return 'App Works!'
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)

