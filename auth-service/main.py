from fastapi import FastAPI

app = FastAPI(
    title="SecureBank Auth Service",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "SecureBank Auth Service Running"
    }