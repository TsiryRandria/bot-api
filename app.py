from flask import Flask, jsonify
from flask_cors import CORS

from api.routes import router

app = Flask(__name__)
CORS(app)

# register routes
app.register_blueprint(router)

@app.route("/")
def home():
    return jsonify({"status": "bot-api running"})

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)