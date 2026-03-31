from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from config import Config
from .db import init_db


def create_app() -> FastAPI:
    app = FastAPI(title=Config.APP_NAME)
    app.mount("/static", StaticFiles(directory="app/static"), name="static")

    @app.on_event("startup")
    def startup() -> None:
        init_db()

    from .routes import router

    app.include_router(router)
    return app
