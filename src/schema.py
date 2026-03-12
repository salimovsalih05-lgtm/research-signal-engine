from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class SignalItem:
    source: str
    title: str
    url: str
    published_at: Optional[str] = None
    raw_text: str = ""
    tags: List[str] = field(default_factory=list)
    importance_score: Optional[float] = None
    ai_summary: Optional[str] = None
