import os
from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
import hashlib

app = FastAPI(title="SOAR AI Triage Engine")

class AlertPayload(BaseModel):
    alert_id: str
    source_ip: str
    user_email: str
    severity: str
    raw_event: dict

def enrich_and_summarize(payload: AlertPayload):
    # Simulated Threat Intelligence Enrichment
    ip_hash = hashlib.sha256(payload.source_ip.encode()).hexdigest()
    reputation_score = "MALICIOUS" if int(ip_hash[:2], 16) > 128 else "BENIGN"
    
    # Structured Prompt for LLM Agent Execution
    llm_summary = (
        f"[AI TRIAGE SUMMARY]\n"
        f"Alert ID: {payload.alert_id}\n"
        f"Impacted User: {payload.user_email}\n"
        f"Threat Intel Status: {reputation_score}\n"
        f"Recommended Action: {'Isolate Host & Revoke Session' if reputation_score == 'MALICIOUS' else 'Monitor'}"
    )
    print(llm_summary)
    return llm_summary

@app.post("/webhook/alert")
async def handle_alert(payload: AlertPayload, background_tasks: BackgroundTasks):
    background_tasks.add_task(enrich_and_summarize, payload)
    return {"status": "processing", "alert_id": payload.alert_id}
