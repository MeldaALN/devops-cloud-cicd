from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "DevOps Cloud API is running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/version")
def version():
    return {"version": "1.0.0"}