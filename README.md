# NotificationClimate

App en Python que consulta el clima del día en cualquier ciudad y envía automáticamente un **correo HTML** con la temperatura actual, máxima y mínima.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![API](https://img.shields.io/badge/OpenWeatherMap-API-orange)
![Email](https://img.shields.io/badge/Gmail-SMTP-red?logo=gmail)

## Que incluye el correo?

- Temperatura actual
- Máxima del día
- Mínima del día
- Condición climática


## Instalación

```bash

git clone https://github.com/DanielMellaMon/NotificationClimate.git
cd NotificationClimate

pip install -r requirements.txt

# 3. Configura tus credenciales
cp .env.example .env
```

---

## Configuración del .env

| Variable | Descripción |
|---|---|
| `WEATHER_API_KEY` | API Key de OpenWeatherMap (gratis) |
| `CITY` | Ciudad a consultar (ej: Santiago) |
| `EMAIL_SENDER` | Tu cuenta Gmail |
| `EMAIL_PASSWORD` | App Password de Gmail |
| `EMAIL_RECEIVER` | Correo destino |

---

## Uso

python app.py

## Tecnologías

- **Python 3.8+**
- **OpenWeatherMap API**
- **Gmail SMTP** (smtplib)
- **python-dotenv**

## Autor

**Daniel Mella** — Desarrollador Junior  
📧 danielmella222002@gmail.com  
🐙 [github.com/DanielMellaMon](https://github.com/DanielMellaMon)