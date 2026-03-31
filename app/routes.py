from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from .db import get_db

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
def index(request: Request):
    db = get_db()
    try:
        db.execute("INSERT INTO visits DEFAULT VALUES")
        db.commit()

        total_visits = db.execute("SELECT COUNT(*) AS total FROM visits").fetchone()["total"]
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={"total_visits": total_visits},
        )
    finally:
        db.close()
