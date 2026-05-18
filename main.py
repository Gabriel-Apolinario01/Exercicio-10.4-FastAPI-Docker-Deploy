from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"mensagem": "API FastAPI rodando com Docker e Azure!"}


@app.get("/alunos")
def listar_alunos():
    return {
        "alunos": [
            {"id": 1, "nome": "Gabriel"},
            {"id": 2, "nome": "Mackenzie"}
        ]
    }


@app.post("/alunos")
def criar_aluno(nome: str):
    return {
        "mensagem": "Aluno criado com sucesso!",
        "nome": nome
    }