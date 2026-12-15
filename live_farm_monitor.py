import os
import urllib.request
import urllib.parse
import json

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

# पिलीवचे GPS Coordinates
LAT, LON = 17.6890, 75.0110
WEATHER_URL = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&current=temperature_2m,relative_humidity_2m,rain,wind_speed_10m,soil_moisture_3_to_9cm&timezone=Asia%2FKolkata"

print("🌱 मदने फार्म (द्राक्ष, आंबा, डाळिंब, पेरू) लाईव्ह डेटा घेत आहे...")

req = urllib.request.urlopen(WEATHER_URL, timeout=10)
w = json.loads(req.read().decode("utf-8"))["current"]

t = w["temperature_2m"]
h = w["relative_humidity_2m"]
r = w["rain"]
wind = w["wind_speed_10m"]
soil = round((w.get("soil_moisture_3_to_9cm", 0.25) or 0.25) * 100, 1)

# १. द्राक्ष (Grapes)
if 20 <= t <= 27 and (h >= 85 or r > 0):
    grape = "⚠️ *डाऊनी मिल्ड्यू धोका!* जास्त आर्द्रता व ओलावा."
elif 25 <= t <= 33 and 40 <= h <= 65:
    grape = "⚠️ *भुरी (Powdery) व थ्रिप्स सूचना:* उबदार हवामान."
else:
    grape = "✅ हवामान सुरक्षित आहे (भुरी/थ्रिप्सवर नियमित लक्ष ठेवा)."

# २. आंबा (Mango)
if 24 <= t <= 32 and 50 <= h <= 75:
    mango = "⚠️ *तुडतुडे व भुरी सूचना:* मोहोराचे/पालवीचे निरीक्षण करा."
elif h >= 80 or r > 0:
    mango = "⚠️ *करपा (Anthracnose) धोका:* दमट हवामान."
else:
    mango = "✅ हवामान सुरक्षित आहे."

# ३. डाळिंब (Pomegranate)
if 25 <= t <= 35 and (h >= 80 or r > 0):
    pomo = "🚨 *तेल्या रोग (Bacterial Blight) हाय-अलर्ट!*"
elif t >= 28 and h <= 55:
    pomo = "⚠️ *थ्रिप्स (चुरडा-मुरडा) सूचना:* उष्ण व कोरडे हवामान, नवीन कोंब तपासावेत."
else:
    pomo = "✅ हवामान सुरक्षित आहे."

# ४. पेरू (Guava)
if t >= 25 and h >= 80:
    guava = "⚠️ *फळमाशी व देवी रोग धोका:* सापळे तपासावेत."
else:
    guava = "✅ हवामान सुरक्षित आहे."

# ५. सिंचन (Water)
if soil <= 30:
    water = f"🚰 *सिंचन अलर्ट:* ओलावा कमी ({soil}%), ठिबक चालू करा."
else:
    water = f"✅ पुरेसा ओलावा आहे ({soil}%)."

report = (
    f"🌍 *मदने फार्म (पिलीव) - लाईव्ह पीक अहवाल*\n"
    f"🕒 वेळ: {w['time']}\n\n"
    f"🌡️ तापमान: *{t} °C* | 💧 आर्द्रता: *{h} %*\n"
    f"🌱 जमीन ओलावा: *{soil} %* | 🌬️ वारा: *{wind} km/h*\n"
    f"🌧️ पाऊस: *{r} mm*\n"
    f"----------------------------------\n"
    f"🍇 *द्राक्ष:* {grape}\n\n"
    f"🥭 *आंबा:* {mango}\n\n"
    f"🍎 *डाळिंब:* {pomo}\n\n"
    f"🍈 *पेरू:* {guava}\n"
    f"----------------------------------\n"
    f"💧 *पाणी नियोजन:* {water}"
)

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
data = urllib.parse.urlencode({"chat_id": CHAT_ID, "text": report, "parse_mode": "Markdown"}).encode("utf-8")
urllib.request.urlopen(urllib.request.Request(url, data=data), timeout=10)

print("✅ मोबाईलवर चारही पिकांचा Telegram रिपोर्ट यशस्वीरीत्या पाठवला!")