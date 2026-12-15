# 🌱 Smart Agro-IoT Telemetry & Automated ChatOps Alerting System

A containerized, real-time agricultural telemetry and micro-climate alerting microservice built for मदने फार्म पिलीव (Madane Farm, Piliv, Maharashtra)—a 35-acre commercial multi-crop farm cultivating Grapes, Kesar Mango, Pomegranate, Guava, Maize, and Sugarcane.

By combining live satellite weather telemetry, root-zone soil moisture tracking, and crop-specific disease rule engines, this system delivers instant, actionable Marathi advisories via Telegram ChatOps to prevent crop losses and optimize drip irrigation.

---

## 🏗️ System Architecture

`text
+-----------------------------------+       +--------------------------------------+
|   Open-Meteo Satellite REST API   |       |   Field Telemetry Simulator / IoT    |
| (Temp, Humidity, Wind, Rain, Soil)|       |   (demo_simulator.py / ESP32 Ready)  |
+-----------------+-----------------+       +------------------+-------------------+
                  |                                            |
                  v                                            v
+----------------------------------------------------------------------------------+
|                    Docker Compose Orchestrated Environment                       |
|  +----------------------------------------------------------------------------+  |
|  |  FastAPI Telemetry Microservice (`alert-service`) & Monitoring Scripts     |  |
|  |  • Pydantic Schema Validation (`/api/v1/telemetry`)                        |  |
|  |  • Multi-Crop Epidemiological Disease & Irrigation Rule Engine             |  |
|  |  • Custom DNS Resolvers (`8.8.8.8` / `1.1.1.1`) & `unless-stopped` Policy  |  |
|  +-------------------------------------+--------------------------------------+  |
+----------------------------------------|-----------------------------------------+
                                         |
                                         v
                    +-----------------------------------------+
                    |       Telegram Bot Webhook API          |
                    |  Localized Marathi ChatOps Advisories   |
                    +-----------------------------------------+




  madane_farm_monitoring/
├── alert-service/
│   ├── Dockerfile            # Lightweight Python 3.11-slim container definition
│   ├── main.py               # FastAPI telemetry endpoints & crop disease rule engine
│   └── requirements.txt      # FastAPI, Uvicorn, Pydantic & HTTP dependencies
├── docker-compose.yml        # Multi-container orchestration, DNS & restart policies
├── live_farm_monitor.py      # Standalone live Open-Meteo telemetry & Telegram poller
├── demo_simulator.py         # Synthetic sensor payload generator for testing alerts
├── .gitignore                # Excludes .env secrets, cache & local virtual environments
└── README.md                 # Project architecture and setup documentation
