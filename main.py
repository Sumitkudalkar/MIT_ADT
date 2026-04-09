#this code gets sensor data of temperature and humidity and soil moisture from esp
#which updates the backend eveyr 3 seconds displaying on frontend

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ← Add this so browser can fetch from different port
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
#adding soil moisture data to the device state

device_state = {
    "node_1": {"Temperature": None, "Humidity": None, "Soil_Moisture": None},
}

@app.post("/sensor-data")
async def receive_data(data: dict, request: Request):
    print(f"POST from: {request.client.host}")
    print("Received:", data)

    device_id         = data.get("device", "unknown")
    temperature_value = data.get("temperature")
    humidity_value    = data.get("humidity")
    soil_value        = data.get("soil_moisture")

    if temperature_value is None or humidity_value is None or soil_value is None:
        return {"status": "error", "message": "missing temperature, humidity, or soil moisture"}

    device_state[device_id] = {
        "Temperature": temperature_value,
        "Humidity": humidity_value,
        "SoilMoisture": soil_value
    }

    print(f"Updated device_state: {device_state}")
    return {"status": "ok"}

@app.get("/sensor-data")    # ← new endpoint for frontend
async def get_sensor_data():
    return device_state