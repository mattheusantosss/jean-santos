from app import create_app
from config import Config

app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("run:app", host=Config.APP_HOST, port=Config.APP_PORT, reload=Config.APP_RELOAD)
