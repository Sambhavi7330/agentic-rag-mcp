import uuid
from mcp.message import MCPMessage
from vectorstore.faiss_store import FAISSStore

# ⚠️ IMPORTANT: shared store instance
from agents.retrieval_agent import store

class CoordinatorAgent:
    def __init__(self, router):
        self.router = router
        self.file_counter = 0

    def reset_session(self):
        # ✅ RESET VECTOR DB + FILE INDEX
        store.reset()
        self.file_counter = 0
        print("[Coordinator] Session reset")

    def ingest(self, filepath):
        file_index = self.file_counter
        self.file_counter += 1

        msg = MCPMessage(
            sender="Coordinator",
            receiver="IngestionAgent",
            msg_type="INGEST",
            payload={
                "filepath": filepath,
                "file_index": file_index
            },
            trace_id=str(uuid.uuid4())
        )

        return self.router.send(msg)

    def query(self, data):
        msg = MCPMessage(
            sender="Coordinator",
            receiver="RetrievalAgent",
            msg_type="QUERY",
            payload={
                "query": data["query"],
                "file_filter": data.get("file_filter"),
                "history": data.get("history", [])
            },
            trace_id=str(uuid.uuid4())
        )

        return self.router.send(msg)