from fastapi import APIRouter
from app.services.ops_service import run_operations_agent

router = APIRouter()

@router.post("/run-agent")
def run_agent():
    result = run_operations_agent()
    return result
