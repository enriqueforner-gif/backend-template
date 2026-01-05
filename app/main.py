from fastapi import FastAPI

app = FastAPI(title="Backend Template")

@app.get("/")
def health():
    return {"status": "ok"}

