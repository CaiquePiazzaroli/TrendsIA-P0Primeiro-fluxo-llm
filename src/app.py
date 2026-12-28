import client

def check_input(input):
    if not input: 
           raise ValueError("Os dados da pergunta não podem serem nulos")
       
def call_llm():
    pergunta = input("Fale uma pergunta para o professor de geografia: ")
    check_input(pergunta)
    prompt_sistema = "Voce é um professor de Geografia, de respostas curtas sobre o que for perguntado para voce."
    resultado = client.call_llm(pergunta, prompt_sistema)
    print(f'Resposta: ${resultado.json()}')

if __name__ == "__main__":
    call_llm()