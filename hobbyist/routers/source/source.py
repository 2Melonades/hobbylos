from fastapi import APIRouter
import uvicorn

router = APIRouter()


@router.get("/sources")
async def get_sources():
    return {"Message": "Hello"}


@router.get("/sources/{id}")
async def get_source():
    return {"Message": "Hello"}


@router.post("/sources")
async def add_source():
    return {"Message": "Hello"}


@router.put("/sources/{id}")
async def update_source():
    return {"Message": "Hello"}


@router.delete("/sources/{id}")
async def delete_source():
    return {"Message": "Hello"}
