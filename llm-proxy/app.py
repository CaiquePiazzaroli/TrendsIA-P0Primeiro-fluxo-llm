import os #Ler as variaveis de ambiente
from dotenv import load_dotenv #Ler as variaveis no .env e colocar nas variaveis de ambiente sempre priorizando as de ambiente
from fastapi import FastAPI

load_dotenv() #le e carrega

#print(os.environ)
#print(os.getenv("PROXY_API_KEY"))

app = FastAPI()

@app.get("/health")
def read_root():
    return {"status": "OK", "api_test": os.getenv("PROXY_API_KEY")}
