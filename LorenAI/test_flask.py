from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "✅ Flask funktioniert! Hallo LorenAI!"

if __name__ == "__main__":
    print("🚀 Test-Server läuft auf http://127.0.0.1:5000")
    app.run(debug=True)
