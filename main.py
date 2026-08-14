from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.trip import router as trip_router
from app.api.travel import router as travel_router
from app.api.planner import router as planner_router


app = FastAPI(title="Travel Mate AI")


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(trip_router)
app.include_router(travel_router)
app.include_router(planner_router)


@app.get("/")
def home():
    return {
        "message": "Travel Mate AI backend is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }