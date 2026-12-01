"""GradeGo question format (question-format.md) as a Pydantic model.

One instance = one line of the exported JSONL.
"""

import re
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

Exam = Literal["JEE Main", "JEE Advanced", "NEET", "MHT-CET"]
Subject = Literal["Physics", "Chemistry", "Maths", "Biology"]
QType = Literal["MCQ_SINGLE", "MCQ_MULTI", "NUMERIC"]
Status = Literal["OK", "DROPPED", "BONUS", "NEEDS_REVIEW"]

ALLOWED_TAGS = {
    "p", "br", "span", "div", "strong", "b", "em", "i", "u", "sub", "sup", "ul", "ol", "li",
    "table", "thead", "tbody", "tr", "th", "td", "img", "code", "pre", "blockquote", "hr",
}
TAG_RE = re.compile(r"</?\s*([a-zA-Z][a-zA-Z0-9]*)")
IMG_SRC_RE = re.compile(r'<img[^>]*\ssrc="([^"]+)"')
SINGLE_DOLLAR_RE = re.compile(r"(?<![\\$])\$(?!\$)")


class Option(BaseModel):
    model_config = ConfigDict(extra="forbid")
    label: Literal["A", "B", "C", "D", "E", "F"]
    body: str

    @field_validator("body")
    @classmethod
    def no_outer_p(cls, v: str) -> str:
        if v.strip().startswith("<p>"):
            raise ValueError("option body must not be wrapped in <p>")
        return v


class NumericAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")
    value: float
    tolerance: float = Field(ge=0)


def check_html(html: str, field: str) -> None:
    bad = {t.lower() for t in TAG_RE.findall(html)} - ALLOWED_TAGS
    if bad:
        raise ValueError(f"{field}: disallowed tags {sorted(bad)}")
    if SINGLE_DOLLAR_RE.search(html):
        raise ValueError(f"{field}: single $ maths delimiter; use \\( \\) or \\[ \\]")


class Question(BaseModel):
    model_config = ConfigDict(extra="forbid")

    external_id: str = Field(pattern=r"^[a-z0-9][a-z0-9-]*$")
    exam: Exam
    exam_year: int = Field(ge=2000, le=2100)
    paper: str | None
    question_no: int = Field(ge=1)
    language: Literal["en"]
    subject: Subject
    chapter: str = Field(min_length=1)
    topic: str | None = None
    type: QType
    difficulty: Literal["EASY", "MEDIUM", "HARD"] | None = None
    question: str = Field(min_length=1)
    options: list[Option]
    answer: list[str] | NumericAnswer
    # Other answers the official key also accepts ("4 OR 5", "(A) OR (A),(C)"), each shaped like `answer`.
    accepted_answers: list[list[str] | NumericAnswer] | None = None
    solution: str | None = None
    images: list[str]
    source_url: str = Field(pattern=r"^https?://")
    answer_key_source: str = Field(min_length=1)
    status: Status

    @model_validator(mode="after")
    def check(self) -> "Question":
        check_html(self.question, "question")
        for o in self.options:
            check_html(o.body, f"option {o.label}")
        if self.solution:
            check_html(self.solution, "solution")

        if self.type == "NUMERIC":
            if self.options:
                raise ValueError("NUMERIC questions have options []")
            if not isinstance(self.answer, NumericAnswer):
                raise ValueError("NUMERIC answer must be {value, tolerance}")
        else:
            labels = [o.label for o in self.options]
            if not 2 <= len(labels) <= 6:
                raise ValueError("MCQ needs 2-6 options")
            if labels != list("ABCDEF"[: len(labels)]):
                raise ValueError(f"option labels must be A.. in order, got {labels}")
            if not isinstance(self.answer, list):
                raise ValueError("MCQ answer must be a list of labels")
            if self.status in ("OK", "BONUS") and not self.answer:
                raise ValueError("MCQ has no answer")
            missing = set(self.answer) - set(labels)
            if missing:
                raise ValueError(f"answer labels {sorted(missing)} not in options")

        if self.accepted_answers is not None:
            if not self.accepted_answers:
                raise ValueError("accepted_answers, when present, must not be empty")
            for alt in self.accepted_answers:
                if self.type == "NUMERIC":
                    if not isinstance(alt, NumericAnswer):
                        raise ValueError("NUMERIC accepted_answers must be {value, tolerance}")
                else:
                    if not isinstance(alt, list) or not alt:
                        raise ValueError("MCQ accepted_answers must be non-empty lists of labels")
                    if set(alt) - {o.label for o in self.options}:
                        raise ValueError(f"accepted answer {alt} not in options")

        html = self.question + "".join(o.body for o in self.options) + (self.solution or "")
        if len(re.findall(r"<img\b", html)) != len(IMG_SRC_RE.findall(html)):
            raise ValueError("<img> with empty or missing src")
        srcs = IMG_SRC_RE.findall(html)
        if sorted(set(srcs)) != sorted(set(self.images)):
            raise ValueError(f"images {self.images} don't match <img> srcs {srcs}")
        for src in srcs:
            if not src.startswith(f"images/{self.external_id}/"):
                raise ValueError(f"image path {src} must be under images/{self.external_id}/")
        return self
