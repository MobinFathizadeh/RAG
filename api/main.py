from fastapi import FastAPI

from api.routes import router


app = FastAPI(
    title="University Educational Assistant API",
    description="RAG-based university educational assistant",
    version="1.0.0"
)

app.include_router(
    router,
    prefix="/api"
)


@app.get("/")
def root():

    return {
        "message": "University Educational Assistant API is running."
    }


@app.get("/api/health")
def health_check():

    return {
        "status": "healthy"
    }