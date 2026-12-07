import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from feed import load, search

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "jobs.json")

app = FastAPI(title="job-feed")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

JOBS = load(DATA_PATH)


@app.get("/jobs")
def jobs(city: str | None = None, q: str | None = None, fresher: bool = True):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher)


@app.get("/")
@app.get("/health")
def health():
    return {"ok": True}


def main():
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))


if __name__ == "__main__":
    main()
