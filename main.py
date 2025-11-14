from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from .database import Base, engine
from . import models
from .routes import users, tests

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Water Quality Monitoring System")

app.include_router(users.router)
app.include_router(tests.router)

templates = Jinja2Templates(directory="app/templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request})
