from fastapi import FastAPI

app = FastAPI(
    title="DevOps AI Assistant",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to DevOps AI Assistant 🚀"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }