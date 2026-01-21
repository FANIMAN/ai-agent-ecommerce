from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router


# Import scheduler
import app.scheduler.daily_job

app = FastAPI(title="AI Operations Coordinator")


origins = [
    "http://localhost:5173", 
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       
    allow_credentials=True,
    allow_methods=["*"],        
    allow_headers=["*"],          
)

app.include_router(router)

@app.get("/")
def health():
    return {"status": "running"}
