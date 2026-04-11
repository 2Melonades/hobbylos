from fastapi import APIRouter
import uvicorn

router = APIRouter()


@router.get("/trends")
async def get_trends():
    return {"Message": "Hello"}


@router.get("/trends/{id}")
async def get_trend():
    return {"Message": "Hello"}


@router.post("/trends")
async def add_trend():
    return {"Message": "Hello"}


@router.put("/trends/{id}")
async def update_trend():
    return {"Message": "Hello"}


@router.delete("/trends/{id}")
async def delete_trend():
    return {"Message": "Hello"}
