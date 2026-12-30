from dotenv import load_dotenv

import os
import requests

load_dotenv()

API_KEY= os.getenv("API_KEY")
BASE_URL=os.getenv("BASE_URL")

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
    response = requests.post(
            endpoint, 
            json = payload, 
            headers=headers,
            timeout=60
        )
    response.raise_for_status() # dispara caso erro seja 4xx ou 5xx
    return response.json()
    
    
def call_llm(user_input, system_input="De uma resposta curta para o usuario"):
    payload = set_payload(user_input, system_input)
    headers = {
        "api-key": f"{API_KEY}"
    }
    return send_payload(payload, headers)

if __name__ == "__main__":
    payload = set_payload(
        "Quais sao os principais filmes o m night shyamalan", 
        "Voce é um critico de cinema especializado em todo tipo de filme"
    )
    
    headers = {
            "api-key": f"{API_KEY}"
    }
    
    result = send_payload(payload, headers)
    
    print(result.content)
    print(result.json())
    print(result.status_code)