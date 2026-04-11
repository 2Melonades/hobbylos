from fastapi import APIRouter
import uvicorn

router = APIRouter()


@router.get("/jobs")
async def get_jobs():
    return {"Message": "Hello"}


@router.get("/jobs/{id}")
async def get_job():
    return {"Message": "Hello"}


@router.post("/jobs")
async def add_job():
    return {"Message": "Hello"}


@router.put("/jobs/{id}")
async def update_job():
    return {"Message": "Hello"}


@router.delete("/jobs/{id}")
async def delete_job():
    return {"Message": "Hello"}
