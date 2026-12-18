"""Точка входа FastAPI-приложения."""
from fastapi import FastAPI

app = FastAPI(title="TaskFlow")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
