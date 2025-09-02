import requests
import json

# Configurações Infobip
API_KEY = "dc5a6ed725228e861783f693114981cd-e9d02444-9882-4ab3-b4e1-5243e5293e6e"
BASE_URL = "https://2m84dw.api-us.infobip.com"
SANDBOX_NUMBER = "447860099299"    # Número sandbox fornecido pela Infobip
DESTINO = "551197244526"           # Seu número em formato internacional (55 + DDD + número)

url = f"{BASE_URL}/whatsapp/1/message/text"

headers = {
    "Authorization": f"App {API_KEY}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

payload = {
    "from": SANDBOX_NUMBER,
    "to": DESTINO,
    "content": {
        "text": "Olá! Essa é uma mensagem de teste enviada via Infobip WhatsApp Sandbox."
    }
}

response = requests.post(url, headers=headers, data=json.dumps(payload))

print("Status:", response.status_code)
try:
    print("Resposta:", json.dumps(response.json(), indent=2, ensure_ascii=False))
except:
    print("Resposta bruta:", response.text)
