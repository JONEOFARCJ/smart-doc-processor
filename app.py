from services.ingest import load_pdf
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():

    return {
        "project":"KnowFlow AI",
        "status":"running"
    }


@app.get("/ask")
def ask(question:str):

    text = load_pdf(
        "uploads/acme_corp_profile.pdf"
    )

    if "leave" in question.lower():

        if "10 leave days" in text.lower():

            return {
                "answer":
                "Interns receive 10 leave days"
            }

    return {
        "answer":
        "Information not found"
    }