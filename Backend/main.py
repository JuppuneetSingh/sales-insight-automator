from fastapi import FastAPI, UploadFile, File, Form
import pandas as pd
from ai_engine import generate_summary
from email_service import send_email

app = FastAPI(title="Sales Insight Automator")

@app.post("/analyze")

async def analyze(file: UploadFile = File(...), email: str = Form(...)):

    df = pd.read_csv(file.file)

    summary = generate_summary(df)

    send_email(email, summary)

    return {"message": "Summary generated and sent to email"}