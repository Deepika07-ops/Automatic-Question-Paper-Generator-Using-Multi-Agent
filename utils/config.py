from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Question:
    id: str
    text: str
    subject: Optional[str] = None
    topic: Optional[str] = None
    difficulty: Optional[str] = None
    blooms_level: Optional[str] = None
    marks: Optional[int] = None
    question_type: Optional[str] = None
    duplicate_of: Optional[str] = None
    confidence: float = 0.0
    flags: List[str] = field(default_factory=list)