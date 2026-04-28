from sentence_transformers import SentenceTransformer, CrossEncoder
from vectorstore.faiss_store import FAISSStore
from mcp.message import MCPMessage

model = SentenceTransformer("all-MiniLM-L6-v2")
store = FAISSStore(384)

# ✅ RERANKER
reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

class RetrievalAgent:
    def handle(self, message, router):

        if message.type == "INGESTION_COMPLETE":
            chunks = message.payload["chunks"]

            texts = [c["text"] for c in chunks]
            embeddings = model.encode(texts)

            store.add(embeddings, chunks)

            print(f"[RetrievalAgent] Stored {len(chunks)} chunks")
            return {"status": "stored"}

        elif message.type == "QUERY":
            query = message.payload["query"]
            query_emb = model.encode(query)

            results = store.search(query_emb, k=8)

            if not results:
                return {
                    "answer": "No documents indexed yet.",
                    "sources": []
                }

            # ✅ FILE FILTER
            file_filter = message.payload.get("file_filter")

            if file_filter is not None:
                results = [
                    r for r in results
                    if f"file{file_filter+1}" in r["source"].lower()
                ]

            if not results:
                return {
                    "answer": "No data found for selected file.",
                    "sources": []
                }

            # ✅ RERANK
            pairs = [(query, r["text"]) for r in results]
            scores = reranker.predict(pairs)

            ranked = sorted(zip(results, scores), key=lambda x: x[1], reverse=True)

            # ✅ DIVERSITY FIX
            seen_sources = set()
            final = []

            for r, _ in ranked:
                if r["source"] not in seen_sources:
                    final.append(r)
                    seen_sources.add(r["source"])
                if len(final) == 3:
                    break

            results = final

            texts = [f"{r['source']}: {r['text']}" for r in results]

            new_msg = MCPMessage(
                sender="RetrievalAgent",
                receiver="LLMAgent",
                msg_type="RETRIEVAL_RESULT",
                payload={
                    "context": texts,
                    "query": query,
                    "history": message.payload.get("history", [])
                },
                trace_id=message.trace_id
            )

            return router.send(new_msg)