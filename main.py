from fastapi import FastAPI, UploadFile, HTTPException
import os
import uuid
from datetime import datetime, timezone

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello, Rohin! Your API is alive."}


UPLOAD_DIR = "uploads"
ALLOWED_EXTENSIONS = {".csv", ".json", ".xlsx", ".xls"}


@app.post("/upload")
async def upload_file(file: UploadFile):
    file_extension = os.path.splitext(file.filename)[1].lower()

    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"File type '{file_extension}' not allowed. Use CSV, JSON, or Excel."
        )

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    return {
        "upload_id": str(uuid.uuid4()),
        "filename": file.filename,
        "size_bytes": len(content),
        "uploaded_at": datetime.now(timezone.utc).isoformat(),
        "status": "uploaded successfully",
        "saved_to": file_path
    }
