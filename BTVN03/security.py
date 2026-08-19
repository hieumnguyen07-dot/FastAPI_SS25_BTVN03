import os
import re
import secrets
from fastapi import HTTPException

def validate_student_id(student_id: str):
    if not student_id or not re.match(r"^SV\d{6}$", student_id.strip().upper()):
        raise HTTPException(status_code=400, detail="Mã sinh viên không hợp lệ.")
    return student_id.strip().upper()

def validate_path_traversal(filename: str):
    if ".." in filename or os.path.isabs(filename):
        raise HTTPException(status_code=400, detail="Tên file không hợp lệ.")
    return os.path.basename(filename)

def generate_safe_filename(student_id: str, assignment_id: int, attempt: int, original_filename: str) -> str:
    ext = os.path.splitext(original_filename)[1].lower()
    rand_str = secrets.token_hex(2)
    return f"{student_id}_assignment_{assignment_id}_attempt_{attempt}_{rand_str}{ext}"

def check_file_constraints(file, assignment: dict):
    filename = validate_path_traversal(file.filename)
    ext = os.path.splitext(filename)[1].lower()
    if ext not in assignment["allowed_extensions"]:
        raise HTTPException(status_code=400, detail="Định dạng file không được phép.")
    
    file.file.seek(0, os.SEEK_END)
    file_size = file.file.tell()
    file.file.seek(0)
    
    if file_size == 0:
        raise HTTPException(status_code=400, detail="File rỗng.")
    
    if file_size > (assignment["max_size_mb"] * 1024 * 1024):
        raise HTTPException(status_code=400, detail="File quá lớn.")
    
    return filename, file_size