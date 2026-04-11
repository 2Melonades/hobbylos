from fastapi import APIRouter
import uvicorn

router = APIRouter()


@router.get("/locations")
async def get_locations():
    return {"Message": "Hello"}


@router.get("/locations/{id}")
async def get_location():
    return {"Message": "Hello"}


@router.post("/locations")
async def add_location():
    return {"Message": "Hello"}


@router.put("/locations/{id}")
async def update_location():
    return {"Message": "Hello"}


@router.delete("/locations/{id}")
async def delete_location():
    return {"Message": "Hello"}
