from fastapi import FastAPI
from pydantic import BaseModel
from src.processor import process_email

app = FastAPI(title="AI Workflow Automation System")

class EmailRequest(BaseModel):
    text: str

@app.post("/process")
def process(request: EmailRequest):
    return process_email(request.text)