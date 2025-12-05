# Google ADK Workshop — Student Assistant Agent

This project is a simple AI agent built using **Google's Agent Development Kit (ADK)**.  
It loads student data from a CSV file, runs using ADK, and receives queries through a Python client (`run_agent.py`).

---

## 🚀 Features
- Loads student records from a CSV file  
- Custom tools inside the agent  
- Runs locally using `adk run my_agent`  
- Python client communicates with agent API  
- Easy to extend and modify  

---

## 📂 Project Structure
Google-ADK-Workshop/
│
├── my_agent/
│ ├── agent.py
│ ├── init.py
│ ├── students.csv (if used)
│
├── run_agent.py
└── README.md


---

## ⚙️ Requirements
- Python 3.10+  
- Google ADK installed  
- Virtual environment activated  
- Install `requests`:
```bash
pip install requests

🛠️ Setup
1️⃣ Create virtual environment
python -m venv venv
.\venv\Scripts\activate

2️⃣ Install Google ADK
pip install google-adk

3️⃣ Install other dependencies
pip install requests

4️⃣ Add students.csv

Place it either at:

D:\gdg\Google-ADK-Workshop\students.csv


or inside:

my_agent/students.csv

▶️ Run the Agent
adk run my_agent


You will see something like:

Agent running at http://127.0.0.1:8080

💬 Call the Agent API

Run:

python run_agent.py


Example expected output:

{"result": "Student found: Ali, Grade A"}

🧪 Example run_agent.py
import requests

url = "http://127.0.0.1:8080/execute"
payload = {"input": "Get student info for ID 123"}

response = requests.post(url, json=payload)
print(response.json())

📌 Notes

If you get {"detail":"Not Found"}, the URL/endpoint is wrong.

Check the correct port shown when starting the agent.

Fix CSV path errors inside agent.py.

👤 Author

Muhib Anwar
Google ADK Workshop Project
