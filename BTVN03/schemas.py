from pydantic import BaseModel
from typing import Optional

class SubmissionResponse(BaseModel):
    student_id: str
    assignment_id: int
    attempt: int
    original_filename: str
    stored_filename: str
    file_size: int
    submitted_at: str

class APIResponse(BaseModel):
    success: bool
    message: str
    data: SubmissionResponse