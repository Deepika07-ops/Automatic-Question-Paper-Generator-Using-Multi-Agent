class SimilarityAgent:
    def __init__(self, threshold=0.85):
        self.threshold = threshold
        self.model = None

    def detect_duplicates(self, questions):
        try:
            from sentence_transformers import SentenceTransformer
            from sklearn.metrics.pairwise import cosine_similarity
            print("[SimilarityAgent] Checking for duplicates...")
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            embeddings = self.model.encode([q.text for q in questions], show_progress_bar=False)
            sim_matrix = cosine_similarity(embeddings)
            count = 0
            for i in range(len(questions)):
                for j in range(i+1, len(questions)):
                    if sim_matrix[i][j] >= self.threshold:
                        questions[j].duplicate_of = questions[i].id
                        questions[j].flags.append(f'DUPLICATE_OF_{questions[i].id}')
                        count += 1
            print(f"[SimilarityAgent] Found {count} duplicate(s)")
        except Exception as e:
            print(f"[SimilarityAgent] Skipped: {e}")
        return questions