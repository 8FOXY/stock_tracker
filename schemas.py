from pydantic import BaseModel, Field


class StockCreate(BaseModel):
    """То, что присылает клиент, когда добавляет тикер."""

    ticker: str = Field(
        ...,
        min_length=1,
        max_length=10,
        description="Тикер акции, например AAPL",
    )

    # TODO (твоя задача): добавь валидатор, который проверяет,
    # что ticker состоит только из букв (A-Z), и приводит его к верхнему регистру.
    # Подсказка: используй @field_validator из pydantic.
    # Сейчас это временно решается в роутере через .upper(), но
    # правильное место для валидации данных — именно схема.


class StockResponse(BaseModel):
    """То, что сервис отдаёт клиенту."""

    id: int
    ticker: str
