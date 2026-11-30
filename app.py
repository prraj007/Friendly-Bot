import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"

from flask import Flask, render_template, request, jsonify, Response, stream_with_context
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Flask configuration
app = Flask(__name__)

app.secret_key = os.getenv("FLASK_SECRET_KEY", "friendly-bot-secret")

# Gemini configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-3.8-flash")

# Initialize Gemini client
client = None

if GEMINI_API_KEY:
    client = genai.Client(api_key=GEMINI_API_KEY)


# Check Gemini connection
def check_gemini():

    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY is missing in .env file")

    if client is None:
        raise ValueError("Gemini client could not be initialized")


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Normal chat API
@app.route("/chat", methods=["POST"])
def chat():

    try:
        check_gemini()

        data = request.get_json()
        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({
                "reply": "Please enter a message."
            }), 400

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=user_message
        )

        if response.text:
            return jsonify({
                "reply": response.text
            })

        return jsonify({
            "reply": "Gemini returned an empty response."
        })

    except Exception as e:

        print("GEMINI ERROR:", repr(e))

        return jsonify({
            "reply": "Gemini is temporarily unavailable. Please try again."
        }), 500


# Streaming chat API
@app.route("/stream", methods=["POST"])
def stream():

    try:
        check_gemini()

        data = request.get_json()
        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({
                "error": "Please enter a message."
            }), 400

        def generate():

            try:
                response = client.models.generate_content_stream(
                    model=MODEL_NAME,
                    contents=user_message
                )

                for chunk in response:

                    if chunk.text:
                        yield chunk.text

            except Exception as e:

                print("GEMINI STREAM ERROR:", repr(e))

                yield "\n\n[Gemini is temporarily unavailable. Please try again.]"

        return Response(
            stream_with_context(generate()),
            content_type="text/plain; charset=utf-8"
        )

    except Exception as e:

        print("STREAM ERROR:", repr(e))

        return jsonify({
            "error": str(e)
        }), 500


# Reset chat
@app.route("/reset", methods=["POST"])
def reset():

    return jsonify({
        "success": True,
        "message": "Chat reset successfully."
    })


# Health check
@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "status": "running",
        "application": "Friendly Bot",
        "model": MODEL_NAME,
        "gemini_configured": bool(GEMINI_API_KEY)
    })


# Run Flask application
if __name__ == "__main__":

    print("--------------------------------")
    print("       FRIENDLY BOT")
    print("--------------------------------")
    print("Model:", MODEL_NAME)
    print("Gemini API configured:", bool(GEMINI_API_KEY))
    print("Server: http://127.0.0.1:5000/")
    print("--------------------------------")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )