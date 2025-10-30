from flask import Flask, render_template, request, jsonify
import subprocess
import json

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_input = request.json.get("message", "")

    try:
        # Ruft das Ollama-Modell lokal auf (z. B. tinyllama oder phi3:mini)
        result = subprocess.run(
            ["ollama", "run", "tinyllama", user_input],
            capture_output=True, text=True
        )
        response = result.stdout.strip()
    except Exception as e:
        response = f"Fehler: {str(e)}"

    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
