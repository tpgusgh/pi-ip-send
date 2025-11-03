
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

# Pi 부팅 상태 저장
pi_statuses = {}

@app.post("/pi-boot")
async def pi_boot(request: Request):
    data = await request.json()
    pi_id = data.get("pi_id")
    ip = data.get("ip")
    status = data.get("status")

    if not pi_id or not ip or not status:
        return JSONResponse({"error": "Missing fields"}, status_code=400)

    pi_statuses[pi_id] = {"ip": ip, "status": status}
    print(f"[BOOT] Pi ID: {pi_id}, IP: {ip}, Status: {status}")
    return {"message": "Received successfully"}

@app.get("/pi-status")
async def get_status():
    return pi_statuses