import smtplib #correo
import requests #API clima
from email.mime.text import MIMEText #cuerpo del correo
from email.mime.multipart import MIMEMultipart #correo con texto e imagen
from dotenv import load_dotenv #leer archivo .env
import os 

# Carga
load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
CITY = os.getenv("CITY")
EMAIL_SENDER = os.getenv("EMAIL_SENDER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_RECEIVER = os.getenv("EMAIL_RECEIVER")

# llama
def get_weather():
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={WEATHER_API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()
    return data

# Armar
def build_email(data):
    temp = round(data["main"]["temp"])
    temp_max= round(data["main"]["temp_max"])
    temp_min = round(data["main"]["temp_min"]) 
    desc = data["weather"][0]["description"]
    city = data["name"]

    return f"""
    <html>
    <body style="font-family:Arial;background:#f0f4f8;padding:20px">

      <div style="max-width:480px;margin:0 auto;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 4px 20px rgba(0,0,0,.1)">

        <div style="background:linear-gradient(135deg,#667eea,#764ba2);color:#fff;padding:30px;text-align:center">
          <h1 style="margin:0"> {city}</h1>
          <p style="font-size:52px;font-weight:700;margin:10px 0">{temp}°C</p>
          <p style="text-transform:capitalize;font-size:18px">{desc}</p>
        </div>

        <div style="padding:24px;display:grid;grid-template-columns:1fr 1fr;gap:12px">
          <div style="background:#fff3e0;border-radius:10px;padding:16px;text-align:center">
            <div style="font-size:12px;color:#e65100"> MÁXIMA</div>
            <div style="font-size:22px;font-weight:700">{temp_max}°C</div>
        </div>

          <div style="background:#e3f2fd;border-radius:10px;padding:16px;text-align:center">
            <div style="font-size:12px;color:#1565c0"> MÍNIMA</div>
            <div style="font-size:22px;font-weight:700">{temp_min}°C</div>
          </div>

        </div>

        <div style="text-align:center;padding:16px;font-size:12px;color:#94a3b8">
          Datos de OpenWeatherMap
        </div>

      </div>
      
    </body></html>
    """

# enviar
def send_email(html):
    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"☀️ Clima en {CITY} hoy"
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER
    msg.attach(MIMEText(html, "html"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())

# main 
if __name__ == "__main__":
    print(f"🌤️  Obteniendo clima para {CITY}...")
    data = get_weather()
    html = build_email(data)
    send_email(html)
    print(f"Correo enviado a {EMAIL_RECEIVER}")