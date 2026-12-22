import httpx

url = "http://127.0.0.1:8000/incident"

payload = {
    "description": "Server memory usage is high",
    "priority": 4
}

response = httpx.post(
    url,
    json=payload,
    timeout=10
)

print(response.status_code)
print(response.json())
print("kk")