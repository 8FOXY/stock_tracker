from fastapi import FastAPI

from routers import stocks

app = FastAPI(
    title="Stock Tracker API",
    description="Учебный сервис отслеживания цен на акции",
    version="0.1.0",
)

app.include_router(stocks.router)


@app.get("/")
def root():
    return {"message": "Stock Tracker API работает. Смотри /docs для документации."}
