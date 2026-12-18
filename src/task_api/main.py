from fastapi import FastAPI

app = FastAPI(title="Task API")

@app.get("/health")
def health():
    return {"status":"UP"}

@app.get("/hello/{name}")
def hello(name: int):
    return f"Hello {name}"