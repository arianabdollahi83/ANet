from fastapi import FastAPI

app = FastAPI(title="SignalDesk")


@app.get("/")
def home():
    return {
        "message": "Welcome to SignalDesk"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }



import psutil

# The interval parameter forces a 1-second sample, matching Task Manager's default.
# Without interval=1, a single-run script would incorrectly report 0.0.
cpu_percent = psutil.cpu_percent(interval=1)

print(f"Total CPU Usage: {cpu_percent}%")

per_core = psutil.cpu_percent(interval=1, percpu=True)
for i, usage in enumerate(per_core):
    print(f"Core {i}: {usage}%")
@app.get("/status")
def status_check():
    return {
        "cpu_usage":f'{psutil.cpu_percent(interval=1)}%',
        "memory": psutil.virtual_memory(),
        "disk": psutil.disk_usage('/'),
        "network":psutil.net_io_counters(),
        "server_status": "running"
    }





from pydantic import BaseModel, Field


class Incident(BaseModel):
    description: str = Field(min_length=5, max_length=1000)
    priority: int = Field(default=1, ge=1, le=5)


@app.post("/incident")
def create_incident(incident: Incident):
    return {
        "message": "Incident received",
        "data": incident.model_dump()
    }
