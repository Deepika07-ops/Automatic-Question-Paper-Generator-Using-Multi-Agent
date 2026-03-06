import asyncio
from agents.ingestion_agent import IngestionAgent
from agents.preprocessing_agent import PreprocessingAgent
from agents.classification_agent import ClassificationAgent
from agents.blooms_agent import BloomsAgent
from agents.similarity_agent import SimilarityAgent
from agents.report_agent import ReportAgent

class Orchestrator:
    def __init__(self, api_key):
        self.ingestion    = IngestionAgent()
        self.preprocessor = PreprocessingAgent()
        self.classifier   = ClassificationAgent(api_key)
        self.blooms       = BloomsAgent(api_key)
        self.similarity   = SimilarityAgent()
        self.reporter     = ReportAgent()

    async def process(self, file_path, output_dir):
        print("\n====== CogniSort Starting ======\n")

        raw = self.ingestion.extract(file_path)
        if not raw:
            print("No questions found.")
            return []

        cleaned = self.preprocessor.process(raw)

        print("\n[Agents Running in Parallel...]")
        classified, blooms_tagged = await asyncio.gather(
            asyncio.gather(*[self.classifier.classify_async(q) for q in cleaned]),
            asyncio.gather(*[self.blooms.tag_async(q) for q in cleaned])
        )

        for i, q in enumerate(classified):
            q.blooms_level = blooms_tagged[i].blooms_level
            if q.confidence < 0.6:
                q.flags.append('LOW_CONFIDENCE_REVIEW')

        final = self.similarity.detect_duplicates(classified)
        self.reporter.generate(final, output_dir)
        return final
