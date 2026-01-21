from fastapi import APIRouter

router = APIRouter()

@router.get("/status")
def v2_status():
    return {"version": "v2", "status": "experimental"}
