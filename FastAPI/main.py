# uvicorn main:app --reload
#Para rodar o código, executar o comando acima no terminal, vai pegar a variável"app" e arquivo "main" e colocar no servidor uvicorn

from fastapi import FastAPI
app = FastAPI()