from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data["message"]

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are NEXUS, a futuristic cyberpunk AI assistant."
            },
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    bot_reply = response.choices[0].message.content

    return jsonify({
        "reply": bot_reply
    })

if __name__ == "__main__":
    app.run(debug=True)