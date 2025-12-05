import requests
import json

# Create session
requests.post("http://localhost:8000/apps/my_agent/users/u1/sessions/s1", json={})

# Run agent
response = requests.post("http://localhost:8000/run", json={
    "appName": "my_agent",
    "userId": "u1",
    "sessionId": "s1",
    "newMessage": {"role": "user", "parts": [{"text": "Create groups for all attendees"}]}
})

# Extract clean JSON
events = response.json()
result = json.loads(events[-1]["content"]["parts"][0]["text"])

print(json.dumps(result, indent=2))