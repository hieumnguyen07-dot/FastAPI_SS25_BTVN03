from datetime import datetime

class SubmissionRecord:
    def __init__(self, student_id, student_name, assignment_id, attempt, original_filename, stored_filename, file_size, note):
        self.student_id = student_id
        self.student_name = student_name
        self.assignment_id = assignment_id
        self.attempt = attempt
        self.original_filename = original_filename
        self.stored_filename = stored_filename
        self.file_size = file_size
        self.note = note
        self.submitted_at = datetime.now().isoformat(timespec="seconds")