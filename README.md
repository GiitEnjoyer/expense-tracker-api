# expense-tracker-api

REST API для учёта расходов по категориям. Написан без фреймворков — только стандартная библиотека Python (`http.server` + `sqlite3`), чтобы разобраться, что вообще происходит "под капотом" у FastAPI/Flask, прежде чем их использовать.

## Запуск

```bash
python3 main.py --port 8000
```

## Эндпоинты

`POST /expenses`
```json
{ "amount": 1200, "category": "спорт", "date": "2026-08-01", "note": "гантели" }
```
`date` и `note` необязательны, дата по умолчанию — сегодня.

`GET /expenses?month=2026-08` — список расходов, фильтр по месяцу опционален.

`GET /summary?month=2026-08` — сумма за период и разбивка по категориям:
```json
{ "total": 2300.0, "count": 3, "by_category": { "спорт": 2000.0, "еда": 300.0 } }
```

`DELETE /expenses/<id>`

## Пример через curl

```bash
curl -X POST localhost:8000/expenses -d '{"amount": 500, "category": "спорт"}'
curl localhost:8000/summary
```

## Тесты

```bash
python3 tests/test_summary.py
python3 tests/test_db.py
```

Бизнес-логика (`app/summary.py`) намеренно вынесена отдельно от HTTP-слоя — её проще тестировать без поднятия сервера.

## Если понадобится масштабировать

На чистом `http.server` есть смысл ехать только для пет-проекта. Для реального продакшена это переписывается на FastAPI + SQLAlchemy практически один в один — структура (`db.py` / `summary.py` / роуты) уже к этому готова.
