from fastapi import APIRouter

router = APIRouter()

@router.get("/signal")
def signal():

    return {
        "signal":"BUY"
    }