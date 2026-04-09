#this code updates the state of LED from backend... here instead of LED we can use pumps



from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

led_command = {"state": "OFF"}   # stored in memory

# ESP polls this every 3 seconds
@app.get("/led-command")
async def get_led():
    return led_command

# Way 1: Dashboard / any frontend calls this
@app.put("/led-command")
async def set_led(data: dict):
    state = data.get("state", "OFF").upper()
    if state not in ("ON", "OFF"):
        return {"status": "error", "message": "state must be ON or OFF"}
    led_command["state"] = state
    print(f"LED set to: {state}")
    return {"status": "ok", "state": state}

# Way 2: Simple browser-friendly GET shortcuts — just open URL in browser
@app.get("/led/on")
async def led_on():
    led_command["state"] = "ON"
    print("LED set to: ON")
    return {"status": "ok", "state": "ON"}

@app.get("/led/off")
async def led_off():
    led_command["state"] = "OFF"
    print("LED set to: OFF")
    return {"status": "ok", "state": "OFF"}