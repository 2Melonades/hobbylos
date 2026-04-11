from fastapi import APIRouter
import uvicorn

router = APIRouter()


@router.get("/companies")
async def get_companies():
    return {"Message": "Hello"}


@router.get("/companies/{id}")
async def get_company():
    return {"Message": "Hello"}


@router.post("/companies")
async def add_company():
    return {"Message": "Hello"}


@router.put("/companies/{id}")
async def update_company():
    return {"Message": "Hello"}


@router.delete("/companies/{id}")
async def delete_company():
    return {"Message": "Hello"}
