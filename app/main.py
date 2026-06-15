from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base
from app.routers import auth_router as auth, member_router as members, trainer_router as trainers, subscription_router as subscriptions
from app.core.dependencies import update_subscription_status_background


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Gym Management System",
    description="A comprehensive gym membership management system",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth.router)
app.include_router(members.router)
app.include_router(trainers.router)
app.include_router(subscriptions.router)

@app.on_event("startup")
async def startup_event():
    
    from app.core.database import SessionLocal
    db = SessionLocal()
    try:
        from app.services.subscription_service import SubscriptionService
        SubscriptionService.update_subscription_status(db)
    finally:
        db.close()

@app.get("/")
def root():
    return {
        "message": "Welcome to Gym Management System API",
    }

