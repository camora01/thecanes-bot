# Guía de Configuración — Bot WhatsApp ThecanesCM
**Tiempo estimado: 30-45 minutos**

---

## PASO 1 — Crear cuenta Meta Developer (gratis)

1. Ve a: https://developers.facebook.com
2. Inicia sesión con tu cuenta de Facebook
3. Click en **"Mis apps"** → **"Crear app"**
4. Selecciona tipo: **"Business"**
5. Ponle nombre: `ThecanesCM Bot`
6. Click **"Crear app"**

---

## PASO 2 — Activar WhatsApp en tu app

1. En el panel de tu app, busca **"WhatsApp"** y click **"Configurar"**
2. Vincula o crea una cuenta de **Meta Business** (si no tienes una)
3. En la sección **"Números de teléfono"**, verás un número de prueba gratuito — úsalo para empezar

---

## PASO 3 — Obtener tus credenciales

Necesitas **3 datos** que irán en el servidor:

| Variable | Dónde encontrarla |
|----------|-------------------|
| `WHATSAPP_TOKEN` | Panel de WhatsApp → "Tokens de acceso" → Token temporal (o permanente si creas uno) |
| `PHONE_NUMBER_ID` | Panel de WhatsApp → "Números de teléfono" → ID del número |
| `VERIFY_TOKEN` | Lo inventas tú — usa: `thecanes_verify_2024` |

---

## PASO 4 — Subir el bot a Railway (gratis para empezar)

1. Ve a: https://railway.app
2. Regístrate con tu cuenta de GitHub (crea una si no tienes)
3. Click **"New Project"** → **"Deploy from GitHub repo"**
4. Sube los 3 archivos del bot: `app.py`, `breeds.py`, `requirements.txt`
5. En **"Variables"**, agrega las 3 variables:
   ```
   WHATSAPP_TOKEN = (tu token de Meta)
   PHONE_NUMBER_ID = (tu ID de número)
   VERIFY_TOKEN = thecanes_verify_2024
   ```
6. Railway te da una URL pública. Ejemplo: `https://thecanes-bot.up.railway.app`

---

## PASO 5 — Configurar el Webhook en Meta

1. En el panel de Meta, ve a **WhatsApp → Configuración → Webhooks**
2. Click **"Editar"**
3. En **URL de callback** escribe: `https://TU-URL-DE-RAILWAY.up.railway.app/webhook`
4. En **Token de verificación** escribe: `thecanes_verify_2024`
5. Click **"Verificar y guardar"**
6. Activa el evento: **`messages`**

---

## PASO 6 — Probar el bot

1. En el panel de Meta → WhatsApp → "Enviar y recibir mensajes"
2. Agrega tu número personal como número de prueba
3. Escríbele al número de prueba desde WhatsApp: *"Hola"*
4. Deberías recibir la respuesta de bienvenida del bot ✅

---

## PASO 7 — Conectar tu número real de ThecanesCM

Cuando todo funcione con el número de prueba:

1. En Meta → WhatsApp → "Números de teléfono" → **"Agregar número de teléfono"**
2. Ingresa el número real de ThecanesCM
3. Meta te pide verificarlo con un código SMS o llamada
4. Una vez verificado, el bot responde desde ese número

> ⚠️ **Nota importante:** Para usar un número real en producción, Meta requiere que tu app pase una revisión de negocio. El proceso tarda 1-3 días hábiles. El número de prueba funciona sin revisión.

---

## Cómo actualizar precios

Los precios están en el archivo `breeds.py`. Para cambiar un precio:

1. Abre `breeds.py`
2. Busca la raza (ejemplo: `"golden"`)
3. Cambia el texto en `"precio_msg"`
4. Vuelve a subir el archivo a Railway

---

## Cómo agregar una raza nueva

En `breeds.py`, copia el bloque de cualquier raza y ajusta:
- `"nombres"`: las formas en que la gente puede escribirla
- `"precio"`: el precio
- `"precio_msg"`: mensaje completo de precio
- `"info"`: información de orientación
- `"escalar"`: `True` si debe derivar a asesor, `False` si responde solo

---

## Soporte

Si algo no funciona, los puntos más comunes de error son:
- Token de WhatsApp vencido (los tokens temporales duran 24h — crear uno permanente)
- URL del webhook mal escrita
- Variables de entorno no guardadas en Railway

---

*Bot desarrollado para ThecanesCM — Marzo 2026*
