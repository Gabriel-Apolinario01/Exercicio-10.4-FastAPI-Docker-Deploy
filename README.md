# FastAPI in Docker

A classroom exercise in packaging a small [FastAPI application](main.py) with [Docker](Dockerfile). It demonstrates request parameters and JSON responses using sample student records.

## Run locally

With Docker running, execute these commands in the repository root.

```sh
docker build -t students-api .
docker run --rm -p 127.0.0.1:8000:8000 students-api
```

Open [the interactive API documentation](http://127.0.0.1:8000/docs) and try the following requests. Use a fictional name.

| Request | Response |
| --- | --- |
| `GET /` | A short welcome message |
| `GET /alunos` | A fixed list of two records |
| `POST /alunos?nome=Alex` | A confirmation containing the supplied name |

The POST endpoint reads a query parameter and returns a response. A subsequent GET still returns the same two records. There is no database in this exercise. Stop the container with Ctrl+C.
