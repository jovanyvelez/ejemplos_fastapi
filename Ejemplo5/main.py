from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def read_root(request: Request):
    return templates.TemplateResponse(name="index.html", request=request, context={})


@app.get("/items")
async def read_item(request: Request, item_id: int):
    return templates.TemplateResponse(
        name="item.html", request=request, context={"item_id": item_id}
    )


@app.get("/user")
async def read_user(request: Request, nombre: str, user_id: int):
    return templates.TemplateResponse(
        name="user.html",
        request=request,
        context={"user_id": user_id, "nombre": nombre},
    )
