from fastapi import FastAPI
from fastapi.responses import JSONResponse

from pokedex_api.app.core.rate_limiter import limiter

from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from pokedex_api.app.db.database import crear_tablas
from pokedex_api.app.middleware.logging import LoggingMiddleware

from pokedex_api.app.routers.pokemon_router import router as pokemon_router
from pokedex_api.app.routers.auth_router import router as auth_router
from pokedex_api.app.routers.pokedex_router import router as pokedex_router
from pokedex_api.app.routers.teams_router import router as teams_router
from pokedex_api.app.routers.v2_router import router as v2_router


app = FastAPI(
    title="API Pokédex",
    description="API REST para la gestión de una Pokédex personal",
    version="1.0.0",
)

app.add_middleware(LoggingMiddleware)

app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request, exc):
    return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"})

app.include_router(v2_router, prefix="/api/v2", tags=["v2"])
app.include_router(teams_router, prefix="/api/v1")
app.include_router(pokemon_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")
app.include_router(pokedex_router, prefix="/api/v1")

@app.on_event("startup")
def on_startup():
    crear_tablas()

@app.get("/")
def raiz():
    return {"mensaje": "La API Pokédex está funcionando correctamente"}
