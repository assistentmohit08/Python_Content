# 
"""Regular Expressions (regex) are patterns written with special symbols that help Python recognize specific parts of text.
They work like a language for searching text.
    
Regex मतलब — एक special formula जिससे Python text के अंदर pattern पहचान सके।
जैसे किसी paragraph में सिर्फ email IDs निकालना।"""



# 🧩 REAL-LIFE ANALOGY
"""Think of regex as a metal detector 🔎 at an airport —
You feed it a pattern (“metal object”), and it scans through a big crowd (text) to find matching people (pattern occurrences).

For example:

You can find all phone numbers from a document.
Or extract all email addresses from a website.
Or clean text by removing special characters."""



# ⚙️ Step 1 — Import the Module

import re 

# step - 2 : basic search example 

"""text = "Mohit is learning Python and loves data science."
match = re.search("Python" , text)

if match:
    print("found" , match.group())
"""
# Explanation:

"""re.search(pattern, text) → searches for the first match

.group() → returns the matched text"""


# ⚙️ Step 3 — Finding Multiple Matches
"""
text = "Python, Java, Python, C++, Python"
result = re.findall("Python", text)
print(result)
"""



# ⚙️ Step 4 — Replace Text
"""text = "I love Java. Java is great!"
new_text = re.sub("Java", "Python", text)
print(new_text)
"""




# ⚙️ Step 5 — Special Symbols (Regex Patterns)
"""| Symbol | Meaning                      | Example                       |
| ------ | ---------------------------- | ----------------------------- |
| `.`    | Any character except newline | `a.b` → matches "acb", "arb"  |
| `^`    | Start of string              | `^Hello`                      |
| `$`    | End of string                | `world$`                      |
| `*`    | 0 or more repetitions        | `go*` → "g", "go", "goo"      |
| `+`    | 1 or more repetitions        | `go+` → "go", "goo"           |
| `?`    | 0 or 1 repetition            | `colou?r` → "color"/"colour"  |
| `\d`   | Digit                        | `\d\d` → "23"                 |
| `\w`   | Word character               | letters, digits, underscore   |
| `\s`   | Space                        | matches space/tab             |
| `{n}`  | Exactly n times              | `\d{4}` → "2025"              |
| `[ ]`  | Set of characters            | `[aeiou]` → matches any vowel |
| `( )`  | Grouping                     | `(ab)+` → "abab"              |
"""




