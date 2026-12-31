import logging
from fastapi import FastAPI

app = FastAPI()
logger = logging.getLogger(__name__)


def run_job(job_id: str) -> None:
    logger.info("job_skipped", extra={"job_id": job_id})


@app.get("/jobs/{job_id}")
def job_status(job_id: str):
    return {"id": job_id}
