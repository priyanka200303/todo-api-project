from fastapi import FastAPI

from database import Base
from database import engine

from routers.auth_router import router as auth_router
from routers.station1_router import router as station1_router
from routers.station2_router import router as station2_router
from routers.file_router import router as file_router


# ==========================================
# CREATE DATABASE TABLES
# ==========================================

Base.metadata.create_all(
    bind=engine
)


# ==========================================
# FASTAPI APP
# ==========================================

app = FastAPI(
    title="FileFlow",
    version="2.0"
)


# ==========================================
# INCLUDE ROUTERS
# ==========================================

app.include_router(
    auth_router
)

app.include_router(
    station1_router
)

app.include_router(
    station2_router
)

app.include_router(
    file_router
)


# ==========================================
# ROOT ENDPOINT
# ==========================================

@app.get("/")
def home():

    return {

        "message":
        "FileFlow API Running",

        "version":
        "2.0"
    }


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/health")
def health():

    return {

        "status":
        "ok"
    }