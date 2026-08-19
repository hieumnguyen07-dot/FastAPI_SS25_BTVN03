import os
import shutil
from fastapi import APIRouter, Form, File, UploadFile, HTTPException
from database import ASSIGNMENTS_DB, SUBMISSIONS_DB
from security import validate_student_id, check_file_constraints, generate_safe_filename
from models import SubmissionRecord
from datetime import datetime

router = APIRouter()
STORAGE_DIR = "storage/submissions"

@router.post("/submissions")
async def submit_assignment(
    student_id: str = Form(...),
    student_name: str = Form(...),
    assignment_id: int = Form(...),
    note: str = Form(None),
    submission_file: UploadFile = File(...)
):
    clean_id = validate_student_id(student_id)
    assignment = ASSIGNMENTS_DB.get(assignment_id)
    if not assignment: raise HTTPException(status_code=404, detail="Bài tập không tồn tại.")
    if not assignment["is_open"]: raise HTTPException(status_code=409, detail="Bài tập đã đóng.")
    
    key = f"{clean_id}_{assignment_id}"
    submissions = SUBMISSIONS_DB.get(key, [])
    attempt = len(submissions) + 1
    if attempt > 3: raise HTTPException(status_code=409, detail="Đã quá số lần nộp.")

    filename, file_size = check_file_constraints(submission_file, assignment)
    stored_name = generate_safe_filename(clean_id, assignment_id, attempt, filename)
    target_dir = os.path.join(STORAGE_DIR, f"assignment_{assignment_id}", clean_id)
    os.makedirs(target_dir, exist_ok=True)
    file_path = os.path.join(target_dir, stored_name)
    
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(submission_file.file, buffer)
    except Exception:
        raise HTTPException(status_code=500, detail="Lỗi lưu file.")
        
    new_sub = SubmissionRecord(clean_id, student_name, assignment_id, attempt, filename, stored_name, file_size, note)
    if key not in SUBMISSIONS_DB: SUBMISSIONS_DB[key] = []
    SUBMISSIONS_DB[key].append(new_sub.__dict__)
    
    return {"success": True, "message": "Thành công", "data": new_sub.__dict__}