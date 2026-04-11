from fastapi import APIRouter
import uvicorn

router = APIRouter()


@router.get("/salaries")
async def get_salaries():
    return {"Message": "Hello"}


@router.get("/salaries/{id}")
async def get_salary():
    return {"Message": "Hello"}


@router.post("/salaries")
async def add_salary():
    return {"Message": "Hello"}


@router.put("/salaries/{id}")
async def update_salary():
    return {"Message": "Hello"}


@router.delete("/salaries/{id}")
async def delete_salary():
    return {"Message": "Hello"}
