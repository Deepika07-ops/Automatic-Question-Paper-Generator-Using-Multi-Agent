import json, os
from collections import Counter

class ReportAgent:
    def generate(self, questions, output_dir):
        os.makedirs(output_dir, exist_ok=True)
        data = [{
            'id': q.id,
            'question': q.text[:100],
            'subject': q.subject,
            'topic': q.topic,
            'difficulty': q.difficulty,
            'blooms_level': q.blooms_level,
            'question_type': getattr(q, 'question_type', 'Unknown'),
            'marks': q.marks,
            'confidence': round(q.confidence, 2),
            'duplicate_of': q.duplicate_of,
            'flags': ', '.join(q.flags)
        } for q in questions]

        with open(f'{output_dir}/categorized.json', 'w') as f:
            json.dump(data, f, indent=2)

        try:
            import pandas as pd
            pd.DataFrame(data).to_excel(f'{output_dir}/categorized.xlsx', index=False)
            print(f"Excel saved: {output_dir}/categorized.xlsx")
        except:
            print("Install pandas & openpyxl for Excel output")

        stats = {
            'total': len(questions),
            'by_subject':    dict(Counter([q.subject for q in questions if q.subject])),
            'by_difficulty': dict(Counter([q.difficulty for q in questions if q.difficulty])),
            'by_blooms':     dict(Counter([q.blooms_level for q in questions if q.blooms_level])),
            'duplicates':    len([q for q in questions if q.duplicate_of]),
        }
        with open(f'{output_dir}/stats.json', 'w') as f:
            json.dump(stats, f, indent=2)

        print("\n========== COGNISORT RESULTS ==========")
        print(f"  Total Questions : {stats['total']}")
        print(f"  Duplicates Found: {stats['duplicates']}")
        print(f"  Subjects        : {stats['by_subject']}")
        print(f"  Difficulty      : {stats['by_difficulty']}")
        print(f"  Bloom's Levels  : {stats['by_blooms']}")
        print("=======================================")
