import re
from utils.models import Question

class IngestionAgent:
    def extract(self, file_path: str):
        ext = file_path.split('.')[-1].lower()
        print(f"[IngestionAgent] Reading: {file_path}")
        if ext == 'pdf':
            text = self._from_pdf(file_path)
        elif ext == 'docx':
            text = self._from_docx(file_path)
        elif ext in ['png', 'jpg', 'jpeg']:
            text = self._from_image(file_path)
        else:
            text = self._from_text(file_path)
        questions = self._split_questions(text)
        print(f"[IngestionAgent] Found {len(questions)} questions")
        return questions

    def _from_pdf(self, path):
        import fitz
        doc = fitz.open(path)
        return ' '.join([page.get_text() for page in doc])

    def _from_docx(self, path):
        from docx import Document
        doc = Document(path)
        return ' '.join([p.text for p in doc.paragraphs])

    def _from_image(self, path):
        import pytesseract
        from PIL import Image
        return pytesseract.image_to_string(Image.open(path))

    def _from_text(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()

    def _split_questions(self, text):
        pattern = r'(?:^|\n)\s*(?:Q\.?\s*)?\d+[.):\s]+'
        parts = re.split(pattern, text, flags=re.MULTILINE)
        return [Question(id=f"q_{i+1:03d}", text=p.strip())
                for i, p in enumerate(parts) if len(p.strip()) > 15]