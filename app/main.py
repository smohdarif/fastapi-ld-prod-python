from fastapi import FastAPI
from .log import configure_logging
from .ld import init_client, close_client
from .routes import router

def create_app() -> FastAPI:
    configure_logging()
    app = FastAPI(title="LD FastAPI Prod Example")

    @app.on_event("startup")
    async def startup_event():
        init_client()

    @app.on_event("shutdown")
    async def shutdown_event():
        close_client()

    app.include_router(router)
    return app
