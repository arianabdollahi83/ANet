from fastapi import FastAPI

app = FastAPI(title="SignalDesk")


@app.get("/")
def home():
    return {
        "message": "Welcome to SignalDesk"
    }


@app.get("/healthh")
def health_check():
    return {
        "status": "healthy"
    }