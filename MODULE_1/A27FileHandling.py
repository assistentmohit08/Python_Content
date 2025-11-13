# 1️⃣ What is File Handling?

# File handling in Python means reading from and writing to files — like text files, CSV files, or JSON files — so that your data can be saved permanently instead of just stored temporarily in memory.

# File handling का मतलब है Python में files से data को पढ़ना और लिखना,
# जैसे .txt, .csv, या .json files।
# इससे हमारा data permanent storage (जैसे hard disk) पर save रहता है,
# memory खत्म होने पर भी delete नहीं होता।


# 2️⃣ Why We Use File Handling

# Because when your program ends, all variables and data are lost.
# To store data permanently, we use files.

# जब program बंद होता है, तो सारी values memory से हट जाती हैं।
# Permanent data store करने के लिए हम files का इस्तेमाल करते हैं।


# 3️⃣ Importance

# ✅ Saves data permanently
# ✅ Useful for data analysis (CSV, JSON)
# ✅ Used in machine learning projects (datasets are files)
# ✅ Helps in logging, configuration, report generation


# 4️⃣ Proper Intuition

# 🧠 Think of file handling like a notebook 📒 —
# You can write, read, or append data anytime.
# When you open it, you perform an operation (read/write),
# and when done, you must close it.


# 5️⃣ File Operations in Python

# There are 4 main modes for handling files:

# | Mode   | Meaning      | Hindi Explanation                     |
# | ------ | ------------ | ------------------------------------- |
# | `'r'`  | Read mode    | केवल पढ़ने के लिए (file होनी चाहिए)   |
# | `'w'`  | Write mode   | पुरानी file को overwrite कर देगा      |
# | `'a'`  | Append mode  | File के अंत में नया data जोड़ता है    |
# | `'r+'` | Read + Write | पढ़ना और लिखना दोनों                  |
# | `'w+'` | Write + Read | पुराना data मिटाकर नया लिखना और पढ़ना |
