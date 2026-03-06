import anthropic, json, asyncio

BLOOMS_VERBS = {
    'Remember':   ['define','list','recall','state','name','identify','what is','who'],
    'Understand': ['explain','describe','summarize','interpret','discuss','why'],
    'Apply':      ['solve','calculate','compute','apply','use','find','determine'],
    'Analyze':    ['analyze','compare','contrast','differentiate','examine'],
    'Evaluate':   ['evaluate','justify','critique','assess','argue','judge'],
    'Create':     ['design','construct','develop','formulate','compose','create','build'],
}

class BloomsAgent:
    def __init__(self, api_key):
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = 'claude-sonnet-4-20250514'

    async def tag_async(self, question):
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self.tag, question)

    def tag(self, question):
        q_lower = question.text.lower()
        for level, verbs in BLOOMS_VERBS.items():
            if any(v in q_lower for v in verbs):
                question.blooms_level = level
                return question
        try:
            prompt = f"""Classify by Bloom's Taxonomy: Remember, Understand, Apply, Analyze, Evaluate, Create

Question: {question.text}

Return ONLY JSON: {{"level": "<level>"}}"""
            msg = self.client.messages.create(
                model=self.model, max_tokens=60,
                messages=[{'role': 'user', 'content': prompt}]
            )
            raw = msg.content[0].text.strip().replace('```json','').replace('```','').strip()
            question.blooms_level = json.loads(raw).get('level', 'Understand')
        except:
            question.blooms_level = 'Understand'
        print(f"  [{question.id}] Bloom's: {question.blooms_level}")
        return question