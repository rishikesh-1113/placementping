from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import router
from app.rag import seed_data

app = FastAPI(title="PlacementPing")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.on_event("startup")
async def startup():
    seed_data()

@app.get("/")
def root():
    return {"message": "PlacementPing API is live 🚀"}
