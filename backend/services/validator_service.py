import os
import json
import re
import requests
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

# =========================================================
# Load .env and Gemini key
# =========================================================
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(dotenv_path=env_path)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("❌ Missing GEMINI_API_KEY")

MODEL_NAME = "gemini-2.5-flash"
GEMINI_URL = (
    f"https://generativelanguage.googleapis.com/v1/models/"
    f"{MODEL_NAME}:generateContent?key={GEMINI_API_KEY}"
)

# =========================================================
# Load Master Schemas
# =========================================================
SCHEMA_PATH = Path(__file__).resolve().parents[1] / "schemas" / "master_schemas.json"

with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
    MASTER_SCHEMAS = json.load(f)

# =========================================================
# Logger
# =========================================================
LOG_PATH = Path(__file__).resolve().parents[1] / "logs"
LOG_PATH.mkdir(exist_ok=True)
LOG_FILE = LOG_PATH / "ai_validation.log"


def log(msg: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat()} - {msg}\n")


# =========================================================
# Helper: extract JSON safely
# =========================================================
def extract_json(text: str):
    text = text.strip()
    text = re.sub(r"^```(json)?", "", text)
    text = re.sub(r"```$", "", text)

    m = re.search(r"\{[\s\S]*\}", text)
    if not m:
        return None

    raw = m.group(0)

    for attempt in [
        lambda s: s,
        lambda s: s.replace("'", '"'),
        lambda s: re.sub(r",\s*}", "}", s),
        lambda s: re.sub(r",\s*]", "]", s),
    ]:
        try:
            return json.loads(attempt(raw))
        except:
            pass

    return None


# =========================================================
# 🧠 Main Validator (UPDATED)
# =========================================================
def validate_fields(extracted_fields: dict, document_type: str = "unknown", deep_check=False):
    """
    Universal validator supporting all financial document types.
    """

    # ---------------------------------------------------------
    # 1. Get schema for detected document type
    # ---------------------------------------------------------
    if document_type not in MASTER_SCHEMAS:
        log(f"Warning: document_type '{document_type}' not in schemas, using 'unknown'")
        document_type = "unknown"
    
    schema = MASTER_SCHEMAS.get(document_type, {})
    required_fields = schema.get("required_fields", [])
    
    # Only use basic fields for unknown types
    if not required_fields:
        required_fields = ["Date", "Amount"]  # Bare minimum for unknown docs
    
    log(f"Validating doc_type={document_type}, required fields: {required_fields}")

    # ---------------------------------------------------------
    # 2. Check field presence
    # ---------------------------------------------------------
    missing = [
        field for field in required_fields 
        if field not in extracted_fields or not extracted_fields[field]
    ]
    present_count = len(required_fields) - len(missing)
    
    # Base score on completeness
    completeness_score = (
        (present_count / len(required_fields)) * 100 if required_fields else 100
    )

    # ---------------------------------------------------------
    # 3. Generate initial summary & status
    # ---------------------------------------------------------
    summary = f"{present_count}/{len(required_fields)} required fields present."
    issues = [f"Missing required fields: {', '.join(missing)}"] if missing else []
    
    # Simplified Status Logic
    status = "Validated" if completeness_score >= 60 else "Failed"

    # ---------------------------------------------------------
    # 4. Deep validation with AI for a better summary
    # ---------------------------------------------------------
    ai_summary = "AI summary not generated for basic validation."
    
    if deep_check and completeness_score > 30:
        prompt = f"""
Analyze the extracted fields from a financial term sheet and provide a concise, one-sentence AI summary of the validation status.

- Document Type: {document_type}
- Extracted Fields: {json.dumps(extracted_fields, indent=2)}
- Required Fields: {required_fields}
- Initial Assessment: {summary} with issues: {issues}

Based on all this, what is the most critical validation outcome? (e.g., "The document is valid but missing the 'Investor' field," or "Validation failed due to multiple missing critical fields like 'Valuation' and 'Investment Amount.'")
Return ONLY the one-sentence summary as a string.
"""
        headers = {"Content-Type": "application/json"}
        payload = {"contents": [{"parts": [{"text": prompt}]}]}

        try:
            log("Sending deep validation request to Gemini for AI summary...")
            resp = requests.post(GEMINI_URL, headers=headers, json=payload, timeout=60)

            if resp.status_code == 200:
                ai_summary = resp.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
            else:
                ai_summary = "Error: AI summary generation failed due to API error."
                issues.append(f"Gemini API error: {resp.status_code}")

        except requests.exceptions.RequestException as e:
            ai_summary = f"Error: AI summary failed due to a network issue: {e}"
            issues.append(str(e))


    # ---------------------------------------------------------
    # 5. Final result
    # ---------------------------------------------------------
    return {
        "document_type": document_type,
        "validated_fields": {k: v for k, v in extracted_fields.items() if k in required_fields},
        "issues": issues,
        "score": round(completeness_score),
        "summary": summary,
        "ai_summary": ai_summary,
        "status": status,
    }
