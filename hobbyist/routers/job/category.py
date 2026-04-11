from fastapi import APIRouter
import uvicorn

router = APIRouter()


@router.get("/categories")
async def get_categories():
    return {"Message": "Hello"}


@router.get("/categories/{id}")
async def get_category():
    return {"Message": "Hello"}


@router.post("/categories")
async def add_category():
    return {"Message": "Hello"}


@router.put("/categories/{id}")
async def update_category():
    return {"Message": "Hello"}


@router.delete("/categories/{id}")
async def delete_category():
    return {"Message": "Hello"}
