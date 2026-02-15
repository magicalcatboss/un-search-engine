import os
import random
import numpy as np
from sentence_transformers import SentenceTransformer

class UnSearchEngine:
    def __init__(self, data_path="data/irrelevant_facts.txt"):
        print("Loading Un-Search Engine Core... (this might take a moment)")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.data = self._load_data(data_path)
        self.embeddings = self.model.encode(self.data, show_progress_bar=True)
        print("Engine initialized. Ready to ignore your intent.")

    def _load_data(self, path):
        if not os.path.exists(path):
            # Fallback if file is missing
            return ["Nothing is here.", "Void.", "Null.", "404 Brain Not Found."]
        with open(path, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f if line.strip()]
        return lines

    def search(self, query):
        # 1. Encode query
        query_embedding = self.model.encode([query])[0]

        # 2. Calculate Cosine Similarity
        # (A . B) / (|A| * |B|)
        # Since SentenceTransformer embeddings are normalized, |A| = |B| = 1
        # So we just need the dot product.
        similarities = np.dot(self.embeddings, query_embedding)

        # 3. Find the LEAST similar (Scanning for lowest score)
        # We'll get the indices of the bottom 5 results to add a bit of randomness
        # so it's not ALWAYS the exact same "worst" result for a fixed query.
        least_similar_indices = np.argsort(similarities)[:5]
        
        # Pick one random from the bottom 5
        chosen_index = random.choice(least_similar_indices)
        
        return self.data[chosen_index]

if __name__ == "__main__":
    # fast test
    engine = UnSearchEngine()
    print("Test Query: 'How to cook eggs'")
    print("Result:", engine.search("How to cook eggs"))
