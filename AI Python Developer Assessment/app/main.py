from fastapi import FastAPI, UploadFile, File, HTTPException
from app.extraction import extract_text
from app.agent import analyze_compliance
from app.correction import correct_violations
from app.models import ComplianceRequest, ComplianceReport, CorrectionRequest

app = FastAPI()

@app.post("/upload", response_model=ComplianceReport)
async def upload(req: ComplianceRequest, file: UploadFile = File(...)):
    if file.content_type not in (
        "application/pdf",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    ):
        raise HTTPException(400, "Only PDF or DOCX allowed")
    text = await extract_text(file)
    return analyze_compliance(text, req.guidelines)

@app.post("/correct", response_model=ComplianceReport)
async def correct(req: CorrectionRequest):
    return correct_violations(req.text, req.guidelines, req.violations)
