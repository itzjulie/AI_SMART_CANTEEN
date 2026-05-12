from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config.firebase import initialize_firebase
from app.config.settings import get_settings
from app.routes import routers

settings = get_settings()
app = FastAPI(title=settings.project_name, version="1.0.0", docs_url="/docs", redoc_url="/redoc")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.on_event("startup")
async def startup() -> None:
    initialize_firebase()


@app.get("/health")
async def health():
    return {"status": "ok", "service": settings.project_name}


for router in routers:
    app.include_router(router, prefix=settings.api_prefix)
