from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from .api.routes.urls import router as urls_router

app = FastAPI(title="URL Shortener API")


@app.get("/")
def home():
    return {"message":"Welcome to shortener"}

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"detail": "Invalid request", "errors": exc.errors()},
    )

app.include_router(urls_router)
