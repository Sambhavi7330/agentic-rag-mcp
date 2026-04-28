from utils.parser import parse_file
from utils.chunking import chunk_text
from mcp.message import MCPMessage

class IngestionAgent:
    def handle(self, message, router):
        filepath = message.payload["filepath"]

        # ✅ GET FILE INDEX
        file_index = message.payload.get("file_index", 0)

        text = parse_file(filepath)

        original_name = filepath.split("\\")[-1]

        # ✅ CRITICAL FIX
        file_name = f"file{file_index+1}_{original_name}"

        chunks = [
            {
                "text": chunk,
                "source": file_name
            }
            for chunk in chunk_text(text)
        ]

        print(f"[IngestionAgent] Parsed {len(chunks)} chunks")

        new_msg = MCPMessage(
            sender="IngestionAgent",
            receiver="RetrievalAgent",
            msg_type="INGESTION_COMPLETE",
            payload={"chunks": chunks},
            trace_id=message.trace_id
        )

        return router.send(new_msg)