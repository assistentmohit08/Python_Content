# 🔹 1. What is JSON?
"""JSON (JavaScript Object Notation) is a lightweight text format used to store and exchange structured data.
It looks like a Python dictionary — with key-value pairs, but it’s written in text.

JSON एक ऐसा format है जिसमें data को key-value pairs में रखा जाता है,
जैसे Python में dictionaries होती हैं।
यह format वेबसाइट्स, APIs, और mobile apps में data भेजने के लिए use किया जाता है।
"""



# 📄 Example JSON File (student.json):
"""{
  "name": "Mohit",
  "age": 22,
  "course": "Data Science",
  "skills": ["Python", "Power BI", "SQL"]
}
"""



# 🔹 2. Why JSON Is So Important
"""✅ JSON is used everywhere — web APIs, cloud platforms, data pipelines, configurations, etc.
✅ Easy to read and language-independent
✅ Compatible with Python, JavaScript, R, Power BI, etc.

📊 Real-world Example:

You call a weather API → It returns data in JSON format

You use Python to extract temperature, humidity, etc."""



# 🔹 3. Python’s json Module
"""Python provides a built-in json module to:

Read JSON → Python objects

Write Python objects → JSON


"""

# We use two main functions:
"""| Function       | Purpose                              |
| -------------- | ------------------------------------ |
| `json.load()`  | Read from a JSON file                |
| `json.dump()`  | Write to a JSON file                 |
| `json.loads()` | Read JSON string (not file)          |
| `json.dumps()` | Convert Python object to JSON string |
"""


# writing {saving} json to a file

"""import json
data = {
    "name":"Mohit",
    "age": 21,
    "course" : "AI and ML",
    "skills":["tensorflow" , "python", "DV"]
}

with open ("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A19Student.json" , "w") as f1:
    json.dump(data , f1 , indent=4)

print("json file save successfully")"""


# append the data
import json
data = {
    "name":"Rohit",
    "age": 22,
    "course" : "AI and ML",
    "skills":["tensorflow" , "python", "DV"]
}

with open ("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A19Student.json" , "a") as f1:
    json.dump(data , f1 , indent=4)

print("json file save successfully")


# Updating a JSON File
"""import json

with open("student.json", "r") as file:
    data = json.load(file)

data["age"] = 23
data["skills"].append("Machine Learning")

with open("student.json", "w") as file:
    json.dump(data, file, indent=4)

print("✅ File updated successfully!")
"""