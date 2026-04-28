from dotenv import load_dotenv
load_dotenv()

from flask import Flask, render_template, request, jsonify
import os

from mcp.router import MessageRouter
from agents.ingestion_agent import IngestionAgent
from agents.retrieval_agent import RetrievalAgent
from agents.llm_agent import LLMAgent
from agents.coordinator import CoordinatorAgent

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

chat_history = []

router = MessageRouter()
router.register("IngestionAgent", IngestionAgent())
router.register("RetrievalAgent", RetrievalAgent())
router.register("LLMAgent", LLMAgent())

coordinator = CoordinatorAgent(router)

# ✅ CRITICAL RESET ON START
coordinator.reset_session()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]

    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    coordinator.ingest(path)

    return jsonify({"status": "uploaded"})

@app.route("/query", methods=["POST"])
def query():
    global chat_history

    data = request.json

    chat_history.append({
        "role": "user",
        "content": data["query"]
    })

    data["history"] = chat_history

    result = coordinator.query(data)

    chat_history.append({
        "role": "assistant",
        "content": result["answer"]
    })

    chat_history = chat_history[-6:]

    return jsonify(result)

if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(debug=True)