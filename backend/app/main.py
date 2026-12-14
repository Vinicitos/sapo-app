from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import settings
from app.core.database import engine
from app.modules.auth.router import router as auth_router
from app.modules.awareness.campaigns import router as campaigns_router
from app.modules.awareness.participants import router as participants_router
from app.modules.awareness.records import router as records_router
from app.modules.awareness.router import router as awareness_router
from app.modules.framework_library.router import router as library_router
from app.modules.maturity.phase import enabled_route
from app.modules.maturity.router import router as maturity_router
from app.modules.organizations.router import router
from app.modules.users.accounts import router as accounts_router
from app.modules.users.directory import router as people_router

app = FastAPI(title="SAPO", version="1.0.0")
app.include_router(campaigns_router, prefix="/api/v1")
app.include_router(participants_router, prefix="/api/v1")
app.include_router(records_router, prefix="/api/v1")
app.include_router(awareness_router, prefix="/api/v1")
app.include_router(people_router, prefix="/api/v1")
app.include_router(accounts_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")
app.include_router(router, prefix="/api/v1")
app.include_router(maturity_router, prefix="/api/v1")
app.include_router(library_router, prefix="/api/v1")


@app.middleware("http")
async def private_cache(request, call_next):
    if settings.maturity_only and not enabled_route(request.url.path, request.method):
        return JSONResponse(
            {"detail": "feature_disabled"}, status_code=404, headers={"Cache-Control": "no-store"}
        )
    response = await call_next(request)
    if not request.url.path.startswith("/api/v1/framework-library"):
        response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/api/v1/health/live")
def live():
    return {"status": "ok"}


@app.get("/api/v1/health/ready")
def ready():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError:
        raise HTTPException(503, "Database unavailable") from None
    return {"status": "ready"}
