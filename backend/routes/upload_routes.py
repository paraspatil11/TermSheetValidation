# backend/routes/upload_routes.py
from fastapi import APIRouter, UploadFile, File, HTTPException
from database.mongodb_config import db
from services import parser_service
import aiofiles
import os
import uuid

router = APIRouter()

UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "..", "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_term_sheet(file: UploadFile = File(...)):
    try:
        # Save the uploaded file
        unique_filename = f"uploaded_{uuid.uuid4().hex}.pdf"
        save_path = os.path.join(UPLOAD_DIR, unique_filename)

        async with aiofiles.open(save_path, "wb") as buffer:
            content = await file.read()
            await buffer.write(content)

        # Extract fields using parser
        print(f"\n📄 Extracting fields from: {save_path}")
        parse_result = parser_service.extract_fields_with_type(save_path)

        print("\n🧩 Parser output:")
        print(parse_result)

        # Extract components
        document_type = parse_result.get("document_type", "unknown")
        extracted_fields = parse_result.get("extracted_fields", {})
        raw_text = parse_result.get("raw_text", "")

        # Fallback safeguard
        if not extracted_fields or "error" in extracted_fields:
            extracted_fields = {"warning": "No structured fields extracted"}

        doc = {
            "filename": file.filename,
            "path": save_path,
            "status": "parsed",
            "document_type": document_type,
            "extracted_fields": extracted_fields,
            "raw_text": raw_text,
        }

        result = await db["uploads"].insert_one(doc)

        return {
            "message": "File uploaded successfully ✅",
            "upload_id": str(result.inserted_id),
            "saved_to": save_path
        }

    except Exception as e:
        print(f"\n❌ Upload failed: {e}")
        raise HTTPException(status_code=500, detail=f"Upload failed: {e}")
