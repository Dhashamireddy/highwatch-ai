
import os
import json
import faiss
import numpy as np

from app.config import INDEX_PATH, CHUNKS_PATH


class VectorStore:

    def __init__(self):
        self.index = None
        self.chunks = []

    def add_documents(self, chunks, embeddings):

        if len(chunks) == 0:
            return

        embeddings = np.array(embeddings, dtype=np.float32)

        dimension = embeddings.shape[1]

        if self.index is None:
            self.index = faiss.IndexFlatIP(dimension)

        self.index.add(embeddings)

        self.chunks.extend(chunks)

    def save(self):

        if self.index is None:
            return

        os.makedirs("data", exist_ok=True)

        faiss.write_index(self.index, INDEX_PATH)

        with open(CHUNKS_PATH, "w", encoding="utf-8") as file:
            json.dump(self.chunks, file, indent=4)

    def load(self):

        if not os.path.exists(INDEX_PATH):
            return False

        if not os.path.exists(CHUNKS_PATH):
            return False

        self.index = faiss.read_index(INDEX_PATH)

        with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
            self.chunks = json.load(file)

        return True

    def search(self, query_embedding, top_k=5):

        if self.index is None or self.index.ntotal == 0:
            return []

        query_embedding = np.array(
            [query_embedding],
            dtype=np.float32
        )

        scores, indices = self.index.search(query_embedding, top_k)

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index == -1:
                continue

            results.append({
                "chunk": self.chunks[index],
                "score": float(score)
            })

        return results
