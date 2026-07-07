from fastapi import APIRouter, HTTPException, status

from schemas import StockCreate, StockResponse

router = APIRouter(prefix="/stocks", tags=["stocks"])

# Временное "хранилище" в памяти. На Этапе 2 заменим на настоящую БД (SQLAlchemy).
# Пока проект перезапускается — все данные теряются, это нормально для этого этапа.
db: dict[int, StockResponse] = {}
_next_id = 1


@router.post("/", response_model=StockResponse, status_code=status.HTTP_201_CREATED)
def add_stock(stock: StockCreate):
    global _next_id

    ticker = stock.ticker.upper()

    for existing in db.values():
        if existing.ticker == ticker:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Тикер {ticker} уже отслеживается",
            )

    new_stock = StockResponse(id=_next_id, ticker=ticker)
    db[_next_id] = new_stock
    _next_id += 1
    return new_stock


@router.get("/", response_model=list[StockResponse])
def list_stocks():
    return list(db.values())


@router.get("/{ticker}", response_model=StockResponse)
def get_stock(ticker: str):
    ticker = ticker.upper()
    for stock in db.values():
        if stock.ticker == ticker:
            return stock
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Тикер не найден")


@router.delete("/{ticker}", status_code=status.HTTP_204_NO_CONTENT)
def delete_stock(ticker: str):
    ticker = ticker.upper()
    for stock_id, stock in list(db.items()):
        if stock.ticker == ticker:
            del db[stock_id]
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Тикер не найден")


# TODO (твоя задача №1): добавь эндпоинт PATCH /stocks/{ticker},
# который позволяет... подумай сам, что тут вообще может быть "обновляемым"
# у тикера на этом этапе. Если ничего не находишь — это подсказка,
# что PATCH здесь может быть просто не нужен. Реши сам и напиши почему.

# TODO (твоя задача №2): сейчас если передать пустой список в GET /stocks/,
# вернётся просто []. Добавь query-параметр ?limit=N и ?offset=N
# для пагинации списка.
