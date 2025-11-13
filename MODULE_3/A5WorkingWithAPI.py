# 
"""Learn how Python talks to the internet — how we send/receive real data (weather, stock prices, etc.)
सीखना कि Python इंटरनेट से data कैसे लेता और भेजता है (जैसे मौसम या शेयर मार्केट का डेटा)।"""



# 💡 Intuition 
"""An API (Application Programming Interface) is like a bridge between your Python program and another application or server.
It lets your code ask for information or send instructions to that service.
"""



# 🧩 Real-life Analogy
"""Imagine you are at a restaurant 🍽️.

You (Python program) want food (data).

The menu tells what’s available (API documentation).

The waiter (API) takes your order and brings the dish from the kitchen (server).

So, your program sends a request, and the API gives a response."""



# 🔹 Step 1: Understanding API Requests
"""We use a Python library called requests to communicate with APIs.

Install it (if not already):
pip install requests

Now import it:
import requests

📤 Sending a GET Request (to get data)
Let’s try a free example:"""


# 
"""
import requests

response = requests.get("https://api.github.com")
print(response.status_code)   # 200 means success
print(response.text)          # Raw text response
"""




# 📦 Step 2: Understanding JSON

"""Most APIs send data in JSON (JavaScript Object Notation) format.
It’s like a Python dictionary — key-value pairs."""
"""
data = response.json()
print(data)
"""


# summary 
"""
| Concept         | Hindi Meaning              |
| --------------- | -------------------------- |
| API             | Data से जुड़ने का तरीका    |
| Request         | Data मांगना                |
| Response        | Server से मिला data        |
| JSON            | Key-value pair वाला format |
| Requests module | API से बात करने का tool    |
"""