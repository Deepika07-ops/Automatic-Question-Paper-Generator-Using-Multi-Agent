import anthropic, json, asyncio

SUBJECTS = ['Mathematics','Physics','Chemistry','Biology','Computer Science',
            'History','Geography','Economics','English','Engineering','Medicine','Law','General']

class ClassificationAgent:
    def __init__(self, api_key):
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = 'claude-sonnet-4-20250514'

    async def classify_async(self, question):
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self.classify, question)

    def classify(self, question):
        prompt = f"""Classify this exam question. Return ONLY JSON.

Question: {question.text}

Return this JSON:
{{
  "subject": "one of {SUBJECTS}",
  "topic": "specific topic",
  "difficulty": "one of: Very Easy, Easy, Medium, Hard, Very Hard",
  "marks_recommended": number 1-20,
  "question_type": "one of: MCQ, Short Answer, Long Answer, Numerical, Essay",
  "confidence": number 0.0 to 1.0
}}"""
        try:
            msg = self.client.messages.create(
                model=self.model, max_tokens=300,
                messages=[{'role': 'user', 'content': prompt}]
            )
            raw = msg.content[0].text.strip().replace('```json','').replace('```','').strip()
            data = json.loads(raw)
            question.subject = data.get('subject', 'General')
            question.topic = data.get('topic', 'Unknown')
            question.difficulty = data.get('difficulty', 'Medium')
            question.marks = data.get('marks_recommended', 5)
            question.question_type = data.get('question_type', 'Short Answer')
            question.confidence = float(data.get('confidence', 0.5))
        except Exception as e:
            question.subject = 'General'
            question.difficulty = 'Medium'
            question.confidence = 0.0
            question.flags.append('CLASSIFICATION_ERROR')
        print(f"  [{question.id}] {question.subject} | {question.difficulty} | confidence: {question.confidence:.2f}")
        return question