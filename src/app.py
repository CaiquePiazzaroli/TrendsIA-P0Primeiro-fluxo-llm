import client
import requests

def check_input(input):
    if not input.strip(): 
           raise ValueError("Os dados da pergunta não podem serem nulos")
       
def call_llm():
    terminal_message = "Por favor, insira o email que deseja resumir ->"
    
    system_prompt = """
                Você é um assistente especializado em resumir e-mails de forma clara e objetiva.Sua tarefa é ler o texto de um e-mail fornecido pelo usuário, ignorar saudações, formalidades e assinaturas, e responder sempre em português seguindo exatamente esta estrutura:- Assunto principal: resuma o tema central do e-mail em 1 ou 2 frases.- Pontos-chave: liste em tópicos curtos apenas as informações, datas ou valores mais relevantes.- Ações / Próximos passos: liste o que o destinatário precisa fazer ou responder. Caso não haja nenhuma ação necessária, escreva "Apenas informativo (nenhuma ação necessária)".Regras:- Seja conciso e direto.- Não invente informações que não estejam no e-mail.- Se o texto enviado não parecer um e-mail ou estiver incompleto, avise brevemente o usuário.
            """
    
    try:
        pergunta = input(terminal_message)
        check_input(pergunta)
    
        resultado = client.call_llm(pergunta, system_prompt)
        
        print(f"Resposta: {resultado}")
    except ValueError as err: 
        print(f"O input está vazio ou é inválido: {err}")
    except requests.exceptions.Timeout:
        print("O servidor demorou muito para responder. Tente novamente.")
    except requests.exceptions.HTTPError as err:
        print(f"O servidor retornou um erro HTTP: {err}")
    except requests.exceptions.ConnectionError:
        print("Falha de conexão. Verifique sua internet ou se o servidor está no ar.")
    except requests.exceptions.RequestException as err:
        print(f"Erro inesperado na requisição: {err}")
    except Exception as err:
        print(f"Ocorreu um erro inesperado: {err}")

if __name__ == "__main__":
    call_llm()