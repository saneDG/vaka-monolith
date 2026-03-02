from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .core.database import create_tables
from .api.routes import auth, lapset, henkilosto, kirjautumiset, vasu

app = FastAPI(
    title="VAKA - Varhaiskasvatuksen Hallinnointi",
    description="Finnish daycare management system",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(lapset.router)
app.include_router(henkilosto.router)
app.include_router(kirjautumiset.router)
app.include_router(vasu.router)

@app.on_event("startup")
async def startup_event():
    create_tables()

@app.get("/")
async def root():
    return {"message": "VAKA API is running", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "environment": settings.environment}