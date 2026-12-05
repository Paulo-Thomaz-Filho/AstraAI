import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

BASE_DIR = Path(__file__).resolve().parent
PERSONA_PATH = BASE_DIR / "persona.txt"
ENV_PATH = BASE_DIR / ".env"

# Pegando os dados para iniciar a IA
load_dotenv(dotenv_path=ENV_PATH)

with open(PERSONA_PATH, "r", encoding="utf-8") as arquivo:
    persona = arquivo.read()

client = genai.Client()

# Daodos de contexto para a integração com o AiStudio
config = types.GenerateContentConfig(
    system_instruction=persona
)

# Transfere os dados para o AiStudio
chat = client.chats.create(
    model="gemini-3.6-flash",
    config=config
)
# Limpa o terminal
os.system("cls")

# Inicio do Chat
print("Chatbot iniciado! Digite 'sair' para encerrar.\n")

while True:
    user_input = input("\nVocê: ")
    if user_input.lower() == "sair":
        break

    response = chat.send_message(user_input)
    print(f"Chatbot: {response.text}")