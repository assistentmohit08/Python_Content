import re

"""text = "Contact us at support@gmail.com or help@company.org"
emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
print(emails)
"""
# 

# """Explanation:
""""
[A-Za-z0-9._%+-]+ → username

@ → symbol

[A-Za-z0-9.-]+ → domain

\.[A-Za-z]{2,} → extension (.com, .org)"""



# 🔹 2. Extract Phone Numbers
text = "Call me at 9876543210 or 9123456789"
numbers = re.findall(r"\b\d{10}\b", text)
print(numbers)



# 🔹 4. Validate Password Strength
password = "Mohit@123"
pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"

if re.match(pattern, password):
    print("✅ Strong Password")
else:
    print("❌ Weak Password")



# 🔹 3. Extract Dates (like 05-11-2025)
text = "Today's date is 05-11-2025 and tomorrow is 06-11-2025"
dates = re.findall(r"\d{2}-\d{2}-\d{4}", text)
print(dates)




# 💬 Hindi Summary
"""
| Concept    | Hindi Meaning                 |
| ---------- | ----------------------------- |
| Regex      | Pattern language to find text |
| re.search  | First match ढूंढना            |
| re.findall | सारे matches निकालना          |
| re.sub     | Replace करना                  |
| \d, \w, \s | Digit, word, space            |
| {}         | कितनी बार repeat होगा         |
"""



