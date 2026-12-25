from datetime import datetime, timezone
from typing import Literal
from uuid import uuid4

from pydantic import BaseModel, Field

Score = int
SUPPORTED_ISSUE_TAGS = (
    "mispronunciation", "code_mix", "proper_noun", "number_format",
    "acronym", "pause", "intonation", "emotion_mismatch",
    "unnatural_rhythm", "audio_artifact", "truncation", "latency",
    "text_omission", "text_insertion", "other",
)

RATING_DIMENSIONS = (
    "intelligibility", "pronunciation", "naturalness",
    "prosodic_fit", "listening_comfort", "text_fidelity",
)


class EvaluationCase(BaseModel):
    case_id: str
    language_code: str
    category: str
    text: str
    intent: str
    expected_notes: str = ""
    tags: list[str] = Field(default_factory=list)


class RatingCreate(BaseModel):
    case_id: str
    run_id: str = Field(default_factory=lambda: str(uuid4()))
    reviewer_id: str = "anonymous"
    reviewer_language_level: Literal["native", "fluent", "learner", "other"] = "native"
    voice_label: str
    settings: dict[str, str | float | int | bool] = Field(default_factory=dict)
    audio_path: str = ""
    latency_ms: float | None = Field(default=None, ge=0)
    audio_duration_seconds: float | None = Field(default=None, gt=0)
    intelligibility: Score = Field(ge=1, le=5)
    pronunciation: Score = Field(ge=1, le=5)
    naturalness: Score = Field(ge=1, le=5)
    prosodic_fit: Score = Field(ge=1, le=5)
    listening_comfort: Score = Field(ge=1, le=5)
    text_fidelity: Score = Field(ge=1, le=5)
    issue_tags: list[str] = Field(default_factory=list)
    affected_span: str = ""
    notes: str = ""
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
