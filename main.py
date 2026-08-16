from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import JSONResponse
from ol import ask
#from api import ask


from web import read_web
from typing import List
import time


app = FastAPI()


pdf_his = ""
web_text = ""
chat_his = []


templates = Jinja2Templates(directory="templates")

@app.get("/")
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

@app.post("/chat")
async def chat(
    request: Request,
    url: str = Form(None)

):

    global web_text
    global chat_his


    lat = 0


    start = time.perf_counter()

    if url:

        web_text = read_web(url)

        prompt = f"""
Web Context:
{web_text}

"""


        ans = ask(prompt)
        end = time.perf_counter()
        lat = round(
                (end - start) / 60,
                2
            )


        return templates.TemplateResponse(
                request=request,
                name="home.html",
                context={
                    "qa_list": chat_his,
                    "ans": ans,
                    "lat": lat
                }
            )