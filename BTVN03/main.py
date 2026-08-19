from fastapi import FastAPI
from routers import submission

app = FastAPI(title="Assignment Submission API")

app.include_router(submission.router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)