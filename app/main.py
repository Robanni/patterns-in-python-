from fastapi import FastAPI
from app.api.fm_routes import router as fm_router
from app.api.af_routes import router as af_router
from app.api.builder_routes import router as builder_router
from app.ui.frontend import setup_ui

app = FastAPI(title="Coffee Shop Simulator")

# Подключаем API
app.include_router(fm_router)
app.include_router(af_router)
app.include_router(builder_router)


setup_ui(app)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
