from fastapi import FastAPI
from pydantic import BaseModel
from diff import diff

app = FastAPI(title="API Contract Analyzer")

class DiffRequest(BaseModel):
    old: dict
    new: dict

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/diff")
def compare(request: DiffRequest):
    return diff(request.old, request.new)

@app.get("/about")
def about():
    return {"project": "API Contract Analyzer", "author": "Hima Bindu", "version": "1.0.0"}