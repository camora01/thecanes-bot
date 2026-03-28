"""
Bot de WhatsApp - ThecanesCM
Tecnología: Python + Flask + Meta WhatsApp Cloud API
"""

import os
import json
import requests
from flask import Flask, request, jsonify
from breeds import BREEDS, WELCOME_MSG, NOT_FOUND_MSG, ADVISOR_MSG

app = Flask(__name__)

# ─────────────────────────────────────────
# CONFIGURACIÓN — Pegar tus credenciales aquí
# ─────────────────────────────────────────
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "thecanes_verify_2024")
ACCESS_TOKEN = os.environ.get("WHATSAPP_TOKEN", "TU_ACCESS_TOKEN_AQUI")
PHONE_NUMBER_ID = os.environ.get("PHONE_NUMBER_ID", "TU_PHONE_NUMBER_ID_AQUI")

# Número del negocio que recibe las notificaciones de escalada
NOTIFY_NUMBER = os.environ.get("NOTIFY_NUMBER", "18299080678")

API_URL = f"https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/messages"


# ─────────────────────────────────────────
# LÓGICA DE DETECCIÓN DE RAZA
# ─────────────────────────────────────────
def detectar_raza(texto: str):
    """
    Busca si el texto contiene el nombre de alguna raza registrada.
    Retorna la clave de la raza o None si no encuentra.
    """
    texto = texto.lower().strip()

    # Primero busca coincidencia exacta o parcial
    for clave, data in BREEDS.items():
        for nombre in data["nombres"]:
            if nombre in texto:
                return clave

    return None


def detectar_intencion(texto: str):
    """
    Detecta si el usuario pregunta por precio, info general,
    quiere hablar con asesor, o es un saludo.
    """
    texto = texto.lower().strip()

    saludos = ["hola", "buenos dias", "buenas tardes", "buenas noches", "buenas", "hi", "hey"]
    precio_keywords = ["precio", "costo", "cuánto", "cuanto", "vale", "valor", "cuestan", "cobran"]
    info_keywords = ["info", "información", "informacion", "como es", "cómo es", "caracteristica",
                     "temperamento", "tamaño", "cuidado", "cuéntame", "cuentame", "dime sobre",
                     "que es", "qué es", "como son", "cómo son"]
    asesor_keywords = ["asesor", "hablar con", "persona", "humano", "agente", "ayuda"]
    cortesias = ["gracias", "excelente", "perfecto", "ok", "okay", "genial", "bien", "entendido",
                 "claro", "listo", "de acuerdo", "chevere", "chévere", "buenisimo", "buenísimo",
                 "super", "súper", "incredible", "increíble", "wow", "👍", "😊", "🙏"]

    # Usar palabra completa para evitar falsos positivos ("hi" dentro de "chihuahua")
    import re
    palabras_texto = set(re.findall(r'\b\w+\b', texto))
    if any(s in palabras_texto or s == texto for s in saludos):
        return "saludo"
    if any(k in texto for k in asesor_keywords):
        return "asesor"
    if any(k in texto for k in cortesias):
        return "cortesia"
    if any(k in texto for k in precio_keywords):
        return "precio"
    if any(k in texto for k in info_keywords):
        return "info"

    # Por defecto, si menciona una raza sin intención clara → precio
    return "precio"


def generar_respuesta(mensaje: str):
    """
    Genera la respuesta del bot según el mensaje recibido.
    """
    intencion = detectar_intencion(mensaje)

    if intencion == "saludo":
        return WELCOME_MSG

    if intencion == "asesor":
        return ADVISOR_MSG

    if intencion == "cortesia":
        return "😊 Con gusto! Si tienes alguna otra pregunta sobre nuestras razas, aquí estamos. ¿En qué más te puedo ayudar?"

    raza = detectar_raza(mensaje)

    if raza is None:
        return NOT_FOUND_MSG

    data = BREEDS[raza]

    if intencion == "info":
        return data["info"]
    else:
        # precio (default)
        return data["precio_msg"]


# ─────────────────────────────────────────
# ENVÍO DE MENSAJES
# ─────────────────────────────────────────
def notificar_negocio(from_number: str, texto_cliente: str, raza: str = None):
    """Envía una notificación al número del negocio cuando hay una escalada."""
    raza_txt = f"*Raza:* {raza}" if raza else "*Consulta:* necesita asesor"
    msg = (
        f"🔔 *Nuevo lead ThecanesCM*\n\n"
        f"*Cliente:* +{from_number}\n"
        f"{raza_txt}\n"
        f"*Mensaje:* {texto_cliente}\n\n"
        f"Respóndele directamente desde este número 👆"
    )
    enviar_mensaje(NOTIFY_NUMBER, msg)
    print(f"🔔 Notificación enviada al negocio sobre cliente {from_number}")


def enviar_mensaje(to: str, texto: str):
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json",
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"body": texto},
    }
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()


# ─────────────────────────────────────────
# WEBHOOK
# ─────────────────────────────────────────
@app.route("/webhook", methods=["GET"])
def verificar_webhook():
    """Meta llama esto una sola vez para verificar el webhook."""
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        print("✅ Webhook verificado correctamente")
        return challenge, 200
    return "Token inválido", 403


@app.route("/webhook", methods=["POST"])
def recibir_mensaje():
    """Recibe y procesa los mensajes entrantes de WhatsApp."""
    data = request.get_json()

    try:
        entry = data["entry"][0]
        changes = entry["changes"][0]
        value = changes["value"]

        # Solo procesar si hay mensajes
        if "messages" not in value:
            return jsonify({"status": "ok"}), 200

        mensaje_data = value["messages"][0]
        from_number = mensaje_data["from"]
        tipo = mensaje_data["type"]

        # Solo procesamos mensajes de texto
        if tipo != "text":
            respuesta = (
                "Por el momento solo proceso mensajes de texto 😊\n"
                "Escríbeme el nombre de la raza que te interesa."
            )
            enviar_mensaje(from_number, respuesta)
            return jsonify({"status": "ok"}), 200

        texto_recibido = mensaje_data["text"]["body"]
        print(f"📩 Mensaje de {from_number}: {texto_recibido}")

        respuesta = generar_respuesta(texto_recibido)
        enviar_mensaje(from_number, respuesta)
        print(f"📤 Respuesta enviada a {from_number}")

        # Notificar al negocio si hay escalada
        raza = detectar_raza(texto_recibido)
        intencion = detectar_intencion(texto_recibido)
        necesita_escalada = (
            intencion == "asesor" or
            (raza and BREEDS[raza].get("escalar", False))
        )
        if necesita_escalada:
            notificar_negocio(from_number, texto_recibido, raza)

    except (KeyError, IndexError) as e:
        print(f"⚠️ Error procesando mensaje: {e}")

    return jsonify({"status": "ok"}), 200


# ─────────────────────────────────────────
# INICIO
# ─────────────────────────────────────────
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"🚀 Bot ThecanesCM corriendo en puerto {port}")
    app.run(host="0.0.0.0", port=port, debug=False)
