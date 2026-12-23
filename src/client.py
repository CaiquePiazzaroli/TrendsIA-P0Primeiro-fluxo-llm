from dotenv import load_dotenv

import os
import requests

load_dotenv()

API_KEY= os.getenv("API_KEY")
BASE_URL=os.getenv("BASE_URL")

headers = {
    "api-key": f"{API_KEY}"
}

def check_parameters():
    if not API_KEY or not BASE_URL: 
       raise ValueError("Parametros de Chave de API ou URL invalidos")
    
def set_payload(prompt:str = "", system_prompt: str = ""):
    return {
        "prompt": prompt,
        "system_prompt": system_prompt
    }

def send_payload(payload, headers):
    check_parameters()
    endpoint = f"{BASE_URL.rstrip('/')}/chat"
    return requests.post(
        endpoint, 
        json = payload, 
        headers=headers,
        timeout=60
    )

if __name__ == "__main__":
    payload = set_payload(
        "Qual é a soma de 10 + 4", 
        "Voce é um professor de matematica, se apresente com nome e grau de escolaridade."
    )
    
    result = send_payload(payload, headers)
    
    print(result.content)
    print(result.json())
    print(result.status_code)