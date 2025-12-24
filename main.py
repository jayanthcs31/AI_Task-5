from fastapi import FastAPI
from pydantic import BaseModel
from utils.gemini_client import explain_code

app = FastAPI(
    title="AI Code Explanation API",
    description="Explains code based on provided API specifications",
    version="1.0.0"
)

class ExplainRequest(BaseModel):
    code: str
    spec: str

class ExplainResponse(BaseModel):
    explanation: str

@app.post("/ai/explain", response_model=ExplainResponse)
def explain(request: ExplainRequest):
    explanation = explain_code(request.code, request.spec)
    return {"explanation": explanation}
