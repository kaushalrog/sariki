from fastapi import FastAPI, HTTPException
from fastapi.responses import PlainTextResponse

from . import __version__
from .models import RatingCreate
from .reporting import build_report, report_markdown
from .store import find_rating, load_cases, load_ratings, save_rating

app = FastAPI(
    title="VaaniLab API",
    description="A reproducible human-evaluation workbench for Indian-language TTS previews.",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {"status": "ok", "service": "vaanilab", "version": __version__}


@app.get("/cases")
def cases():
    return load_cases()


@app.get("/cases/{case_id}")
def case(case_id: str):
    row = next((item for item in load_cases() if item.get("case_id") == case_id), None)
    if row is None:
        raise HTTPException(status_code=404, detail="Unknown case_id")
    return row


@app.post("/ratings", status_code=201)
def create_rating(payload: RatingCreate):
    known_ids = {row["case_id"] for row in load_cases()}
    if payload.case_id not in known_ids:
        raise HTTPException(status_code=404, detail="Unknown case_id")
    row = payload.model_dump(mode="json")
    try:
        save_rating(row)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    return {"saved": True, "run_id": payload.run_id}


@app.get("/ratings")
def ratings():
    return load_ratings()


@app.get("/ratings/{run_id}")
def rating(run_id: str):
    row = find_rating(run_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Unknown run_id")
    return row


@app.get("/report")
def report():
    return build_report(load_ratings())


@app.get("/report/markdown", response_class=PlainTextResponse)
def report_as_markdown():
    return report_markdown(build_report(load_ratings()))
