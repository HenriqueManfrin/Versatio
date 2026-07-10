import requests

# Variáveis ambiente do projeto
modelo = "llama3.2:latest"
url = "http://localhost:11434/api/chat"
pergunta_usuario = input("Sua mensagem: ")

# Definições obrigatórias do Ollama
payload = {
    "model": modelo,
    "messages": [{"role": "user", "content": pergunta_usuario}],
    "stream": False,
}

# Requisição de chamada
try:
    response = requests.post(url, json=payload)
    data = response.json()
    print(data["message"]["content"])

# Captura de erro caso o Ollama esteja 'offline'
except requests.exceptions.ConnectionError:
    print("ERROR: Ollama está offline, O serviço está temporariamente indisponível. Por favor certifique-se que o Ollama está rodando localmente.")



