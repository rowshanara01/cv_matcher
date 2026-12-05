"""
Web অ্যাপ: uvicorn app:app --reload   ->  http://localhost:8000
API ডকস: http://localhost:8000/docs
"""
import io, json
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from matcher import match

BASE = Path(__file__).parent
DEFAULT_JOBS = json.loads((BASE / "data" / "jobs.json").read_text(encoding="utf-8"))
app = FastAPI(title="AI CV-Job Matcher")


class Job(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=10, max_length=8000)


class MatchIn(BaseModel):
    cv: str = Field(min_length=30, max_length=20000)
    jobs: list[Job] | None = None          # না দিলে ডিফল্ট ৬টা চাকরি
    mode: str = "tfidf"                    # "embed" = আরও স্মার্ট (sentence-transformers লাগবে)


@app.get("/")
def home():
    return FileResponse(BASE / "index.html")


@app.post("/api/match")
def api_match(body: MatchIn):
    jobs = [j.model_dump() for j in body.jobs] if body.jobs else DEFAULT_JOBS
    try:
        return {"results": match(body.cv, jobs, body.mode)}
    except ImportError:
        raise HTTPException(501, "embed মোডের জন্য: pip install sentence-transformers")


@app.post("/api/extract-pdf")
async def extract_pdf(file: UploadFile = File(...)):
    try:
        from pypdf import PdfReader
    except ImportError:
        raise HTTPException(501, "pip install pypdf")
    reader = PdfReader(io.BytesIO(await file.read()))
    text = "\n".join((p.extract_text() or "") for p in reader.pages)
    if len(text.strip()) < 30:
        raise HTTPException(422, "PDF থেকে লেখা পাওয়া যায়নি (স্ক্যান করা ছবি হতে পারে)")
    return {"text": text}
