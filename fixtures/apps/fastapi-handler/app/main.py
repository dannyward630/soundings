import logging
from fastapi import FastAPI

app = FastAPI()
logger = logging.getLogger(__name__)


@app.post("/jobs")
async def create_job(payload: dict):
    logger.info("creating job %s", payload)
    return {"ok": True}
