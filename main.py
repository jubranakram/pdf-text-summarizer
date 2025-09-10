from fastapi import FastAPI, File, Form, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

import io 
import pdfplumber
from PyPDF2 import PdfReader

from utils import extract_text_from_pdf, summarize_text

import nltk
nltk.download("punkt", quiet=True)
nltk.download("stopwords", quiet=True)



app = FastAPI()
templates = Jinja2Templates(directory='templates')

app.mount("/static", StaticFiles(directory="static"), name="static")



@app.get("/", response_class=HTMLResponse)
async def form(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request
        }
    )

@app.post("/upload", response_class=HTMLResponse)
async def upload_pdf(
    request: Request,
    file: UploadFile = File(...),
    summarizer: str = Form("LexRank"),
    sentences: int = Form(5)
    ):
    pdf_bytes = await file.read()
    text = extract_text_from_pdf(pdf_bytes)
    summary = summarize_text(text, summarizer, sentences)
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "summary": summary
        }
    )
    