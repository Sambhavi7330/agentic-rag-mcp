import faiss
import numpy as np

class FAISSStore:
    def __init__(self, dim):
        self.dim = dim
        self.index = faiss.IndexFlatL2(dim)
        self.texts = []

    def add(self, embeddings, texts):
        embeddings = np.array(embeddings).astype("float32")
        self.index.add(embeddings)
        self.texts.extend(texts)

    def search(self, query_embedding, k=5):
        if len(self.texts) == 0:
            return []

        query_embedding = np.array([query_embedding]).astype("float32")

        D, I = self.index.search(query_embedding, k)

        results = []
        for i in I[0]:
            if i < len(self.texts):
                results.append(self.texts[i])

        return results

    def reset(self):
        # ✅ CORRECT RESET
        self.index = faiss.IndexFlatL2(self.dim)
        self.texts = []