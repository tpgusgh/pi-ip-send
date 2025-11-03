#라즈베리파이용 python 스크립트
import requests
import socket

# 서버 URL
SERVER_URL = "https://example.com/pi-boot"  # 실제 서버 주소로 바꾸세요

# 자기 IP 가져오기
def get_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80)) # 와이파이 되는지 확인용
        ip = s.getsockname()[0]
    except Exception:
        ip = "Unknown"
    finally:
        s.close()
    return ip

payload = {
    "pi_id": "raspi01",        # 라즈베리파이 식별자
    "ip": get_ip(),
    "status": "booted"
}

try:
    response = requests.post(SERVER_URL, json=payload, timeout=5)
    if response.status_code == 200:
        print("Boot notification sent successfully!")
    else:
        print(f"Failed to send notification. Status code: {response.status_code}")
except Exception as e:
    print(f"Error sending notification: {e}")





#==============================================================================================




#응답 서버용 Python 스크립트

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
