from fastapi import FastAPI

app= FastAPI()

@app.get("/")

def home():
    return {
        "project":"Deployslot",
        "status":"Running"
    }