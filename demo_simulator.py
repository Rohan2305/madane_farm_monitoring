import requests
import time

API_URL = "http://localhost:8000/api/v1/telemetry"

test_cases = [
    {
        "title": "१. द्राक्ष बाग - डाऊनी मिल्ड्यू धोका चाचणी",
        "payload": {
            "plot_id": "GRAPE-PLOT-A",
            "crop_type": "grapes",
            "temperature": 23.5,
            "humidity": 89.0,
            "leaf_wetness": 82.0,
            "soil_moisture": 60.0
        }
    },
    {
        "title": "२. पेरू बाग - फळमाशी व देवी रोग धोका चाचणी",
        "payload": {
            "plot_id": "GUAVA-PLOT-B",
            "crop_type": "guava",
            "temperature": 28.0,
            "humidity": 86.0,
            "leaf_wetness": 70.0,
            "soil_moisture": 55.0
        }
    },
    {
        "title": "३. पेरू बाग - पाणी पाळी (ठिबक) अलर्ट चाचणी",
        "payload": {
            "plot_id": "GUAVA-PLOT-B",
            "crop_type": "guava",
            "temperature": 33.0,
            "humidity": 45.0,
            "leaf_wetness": 10.0,
            "soil_moisture": 24.0
        }
    }
]

print("🌱 मदने फार्म - द्राक्ष व पेरू बाग सिम्युलेटर सुरू होत आहे...\n")

for case in test_cases:
    print(f"👉 {case['title']}...")
    try:
        response = requests.post(API_URL, json=case["payload"])
        print(f"✅ सर्व्हर रिस्पॉन्स: {response.json()}\n")
    except Exception as e:
        print(f"❌ कनेक्शन एरर: {e}\n")
    time.sleep(3)