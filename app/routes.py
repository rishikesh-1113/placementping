from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.orchestrator import run_placement_pipeline

router = APIRouter()

class SearchRequest(BaseModel):
    company: str

class CompareRequest(BaseModel):
    companies: list[str]

@router.post("/search")
async def search(req: SearchRequest):
    try:
        data = run_placement_pipeline(req.company)
        return {"success": True, "data": data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/compare")
async def compare(req: CompareRequest):
    results = []
    for company in req.companies:
        try:
            data = run_placement_pipeline(company)
            results.append(data)
        except Exception as e:
            results.append({"company": company, "error": str(e)})
    return {"success": True, "comparison": results}

@router.get("/health")
def health():
    return {"status": "ok"}
