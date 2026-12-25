from fastapi import FastAPI

app = FastAPI(title="Expense API")


@app.get("/health")
def root():
    return {"status": "OK"}
