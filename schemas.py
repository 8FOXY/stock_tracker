from pydantic import BaseModel, Field, field_validator


class StockCreate(BaseModel):
    """То, что присылает клиент, когда добавляет тикер."""

    ticker: str = Field(
        ...,
        min_length=1,
        max_length=5,
        description="Тикер акции, например AAPL",
    )

    @field_validator("ticker")
    def validate_ticker(cls, value: str) -> str:
        if not value.isalpha():
            raise ValueError("Тикер должен содержать только буквы")
        try:
            value.encode('ascii')
            return value.upper()
        except UnicodeEncodeError:
            raise ValueError("Тикер должен содержать только латинские буквы")   

class StockResponse(BaseModel):
    """То, что сервис отдаёт клиенту."""

    id: int
    ticker: str
