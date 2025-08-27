from fastapi import FastAPI

app = FastAPI(title="DistressDesk API")

@app.get("/")
def root():
    return {"message": "DistressDesk API is running"}
