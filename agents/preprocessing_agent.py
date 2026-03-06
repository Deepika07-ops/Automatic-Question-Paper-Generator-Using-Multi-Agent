import re

class PreprocessingAgent:
    def process(self, questions: list):
        print(f"[PreprocessingAgent] Cleaning {len(questions)} questions...")
        cleaned = []
        for q in questions:
            q.text = re.sub(r'\s+', ' ', q.text).strip()
            if len(q.text) > 10:
                cleaned.append(q)
        print(f"[PreprocessingAgent] {len(cleaned)} questions after cleaning")
        return cleaned