from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow all (for demo)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

logs = []

@app.get("/")
def home():
    return {"status": "running"}

@app.post("/save")
async def save(request: Request):
    data = await request.json()
    ip = request.client.host

    entry = {
        "ip": ip,
        "lat": data.get("lat"),
        "lon": data.get("lon"),
        "accuracy": data.get("accuracy"),
        "userAgent": data.get("userAgent")
    }

    logs.append(entry)
    print(entry)

    return {"status": "saved"}

@app.get("/logs")
def get_logs():
    return logs