import os
import requests
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Madane Orchard Alert Engine - Grapes & Guava")

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

class SensorData(BaseModel):
    plot_id: str
    crop_type: str        # "grapes" किंवा "guava"
    temperature: float
    humidity: float
    leaf_wetness: float
    soil_moisture: float

def send_telegram_alert(message: str):
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print(f"\n📢 [TELEGRAM DEMO ALERT]:\n{message}\n" + "="*50)
        return 200

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    try:
        res = requests.post(url, json=payload, timeout=10)
        return res.status_code
    except Exception as e:
        print(f"Telegram API Error: {e}")
        return 500

@app.get("/health")
def health():
    return {"status": "healthy", "crops_monitored": ["grapes", "guava"]}

@app.post("/api/v1/telemetry")
async def process_telemetry(data: SensorData):
    alerts_triggered = []

    # १. द्राक्ष बाग लॉजिक (Grapes Logic)
    if data.crop_type.lower() == "grapes":
        if (20.0 <= data.temperature <= 27.0) and data.humidity >= 85.0 and data.leaf_wetness >= 75.0:
            msg = (
                f"🍇 *द्राक्ष बाग: डाऊनी मिल्ड्यू धोका!* ({data.plot_id})\n\n"
                f"🌡️ तापमान: {data.temperature}°C\n"
                f"💧 आर्द्रता: {data.humidity}%\n"
                f"🍃 पानावरील ओलावा: {data.leaf_wetness}%\n\n"
                f"⚠️ *सल्ला:* बागेत डाऊनी रोगासाठी अत्यंत अनुकूल वातावरण आहे. कृपया बागेची पाहणी करून प्रतिबंधात्मक फवारणीचे नियोजन करा."
            )
            send_telegram_alert(msg)
            alerts_triggered.append("Downy Mildew Risk")

        elif (25.0 <= data.temperature <= 32.0) and (40.0 <= data.humidity <= 65.0):
            msg = (
                f"🍇 *द्राक्ष बाग: भुरी (Powdery) रोग सूचना* ({data.plot_id})\n\n"
                f"🌡️ तापमान: {data.temperature}°C | 💧 आर्द्रता: {data.humidity}%\n\n"
                f"⚠️ *सल्ला:* उबदार व दमट-कोरड्या वातावरणामुळे घडांवर व पानांवर भुरी रोगाचा प्रादुर्भाव होऊ शकतो."
            )
            send_telegram_alert(msg)
            alerts_triggered.append("Powdery Mildew Risk")

    # २. पेरू बाग लॉजिक (Guava Logic)
    elif data.crop_type.lower() == "guava":
        if data.temperature >= 25.0 and data.humidity >= 82.0:
            msg = (
                f"🍈 *पेरू बाग: फळमाशी व देवी रोग इशारा!* ({data.plot_id})\n\n"
                f"🌡️ तापमान: {data.temperature}°C\n"
                f"💧 आर्द्रता: {data.humidity}%\n\n"
                f"⚠️ *सल्ला:* दमट हवामानामुळे पेरूवर देवी/खैऱ्या रोग आणि फळमाशीचा प्रादुर्भाव वाढू शकतो. रक्षक सापळे (Fruit Fly Traps) तपासावेत."
            )
            send_telegram_alert(msg)
            alerts_triggered.append("Guava Anthracnose / Fruit Fly Risk")

    # ३. दोन्ही बागांसाठी पाणी नियोजन (Soil Moisture)
    if data.soil_moisture <= 30.0:
        crop_name = "द्राक्ष" if data.crop_type.lower() == "grapes" else "पेरू"
        msg = (
            f"💧 *{crop_name} बाग: सिंचन (पाणी) अलर्ट* ({data.plot_id})\n\n"
            f"🌱 जमिनीतील ओलावा: *{data.soil_moisture}%* (कमी झाला आहे)\n"
            f"🌡️ बागेतील तापमान: {data.temperature}°C\n\n"
            f"🚰 *सल्ला:* मुळांच्या कक्षेतील ओलावा कमी झाला असून ठिबक सिंचन चालू करण्याची गरज आहे."
        )
        send_telegram_alert(msg)
        alerts_triggered.append("Low Soil Moisture Alert")

    if alerts_triggered:
        return {"status": "ALERT_TRIGGERED", "plot": data.plot_id, "alerts": alerts_triggered}

    return {"status": "NORMAL", "plot": data.plot_id, "message": "बागेतील हवामान सुरक्षित आहे."}docker run --rm -v "${PWD}:/app" -w /app python:3.11-slim python live_farm_monitor.py