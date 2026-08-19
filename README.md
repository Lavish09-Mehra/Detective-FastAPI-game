# Detective Case Management API

A FastAPI-based REST API for managing detectives, cases, and suspects. Data is stored in local JSON files.

## Requirements

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic

## Installation

```bash
pip install fastapi uvicorn
```

## Run the server

```bash
uvicorn server:app --reload
```

Interactive API docs (Swagger UI): http://127.0.0.1:8000/docs

## Storage

| File           | Data                          |
| -------------- | ----------------------------- |
| `detevtive.json` | Detectives                  |
| `case.json`    | Cases                         |
| `suspects.json`| Suspects (created on first use) |

## Endpoints

### Health

| Method | Endpoint | Description       |
| ------ | -------- | ----------------- |
| GET    | `/`      | Server health check |

### Detectives

| Method | Endpoint                                        | Description                |
| ------ | ----------------------------------------------- | -------------------------- |
| GET    | `/detectives`                                   | Get all detectives         |
| POST   | `/create-detective`                             | Create a detective         |
| PUT    | `/update-detective/{id_number}`                 | Update a detective by id   |
| DELETE | `/delete-detective/{id_number}`                 | Delete a detective by id   |

### Cases

| Method | Endpoint                 | Description               |
| ------ | ------------------------ | ------------------------- |
| GET    | `/cases`                 | Get all cases             |
| POST   | `/create-case`           | Create a case             |
| PUT    | `/update-case/{title}`   | Update a case by title    |
| DELETE | `/delete-case/{title}`   | Delete a case by title    |

### Suspects

| Method | Endpoint                     | Description                           |
| ------ | ---------------------------- | ------------------------------------- |
| GET    | `/suspects`                  | Get all suspects                      |
| GET    | `/suspects/{case_title}`     | Get suspects for a specific case      |
| POST   | `/create-suspect`            | Create a suspect                      |
| PUT    | `/update-suspect/{id}`       | Update a suspect by id                |
| DELETE | `/delete-suspect/{id}`       | Delete a suspect by id                |

## Example requests

### Create a detective

```bash
curl -X POST http://127.0.0.1:8000/create-detective \
  -H "Content-Type: application/json" \
  -d '{"detective":"Python","experience":3,"specialization":["Murder cases","Hunter"],"country":"XYZ","id_number":1}'
```

### Get suspects for a case

```bash
curl http://127.0.0.1:8000/suspects/Murder%20at%20Lakeside
```

---

Made by Lavish Mehra
github -> https://github.com/Lavish09-Mehra