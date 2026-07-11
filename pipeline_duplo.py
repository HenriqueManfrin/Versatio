# função
# perguntar(modelo, messages)

pergunta_usuario = input("Digite aqui: ")

import requests

# Função Inicial (NÃO MEXA HENRIQUE !!!!!!!!)
def question(model, messages):
    # Definições obrigatórias do Ollama
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
    }
    url = 'http://localhost:11434/api/chat'""

    # Requisição de chamada (NÃO MEXA AQUI HENRIQUE !!!)
    try:
        response = requests.post(url, json=payload)
        data = response.json()
        return data["message"]["content"]

    # Captura de erro caso o Ollama esteja 'offline'
    except requests.exceptions.ConnectionError:
        return(
            "ERROR: Ollama está offline, O serviço está temporariamente indisponível. Por favor certifique-se que o Ollama está rodando localmente.")

resposta_a = question("llama3.2:latest", [{"role": "user", "content": pergunta_usuario}])

instrucao_para_b = (
    f"Pergunta original: {pergunta_usuario}\n\n"
    f"Outro assistente de IA respondeu: {resposta_a}\n\n"
    "Avalie essa resposta: aponte o que está certo, corrija o que estiver errado, "
    "e complemente com o que faltou."
)

contexto_b = [{"role": "user", "content": instrucao_para_b}]

resposta_b = question("gemma:latest", contexto_b)

print("\033[94m=== Modelo A (llama3.2) ===\033[0m")
print(resposta_a)
print("\033[94m\n=== Modelo 2 (gemma), avaliando a resposta do A ===\033[0m")
print(resposta_b)