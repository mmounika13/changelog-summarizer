from fastapi import FastAPI
from pydantic import BaseModel
from src.summarizer import summarize_commits

app = FastAPI(title="Changelog Summarizer API")

class CommitRequest(BaseModel):
    commits: list[str]

@app.post("/summarize")
def summarize(request: CommitRequest):
    summary = summarize_commits(request.commits)
    return {"summary": summary}
