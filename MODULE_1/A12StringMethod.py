# String methods are built-in functions in Python that allow you to manipulate, analyze, or transform strings without writing complex code.

# Why We Use String Methods
# To modify text (e.g., capitalize, lowercase)

# To search or find patterns in text

# To format or clean data efficiently


text ="Radhe - krishna "

# len
print(len(text))

# uppercase and lower case 
print(text.upper())
print(text.lower())

# string
print(text.strip())  # removes leading/trailing spaces


# replace substring 
print(text.replace("krishna" , "Shyam"))

print(text)
# find substring 
print(text.find("krishna"))  # returns starting index
print(text.find("kkkrishna"))  


# check start and end
print(text.startswith("Radhe"))  # True
print(text.endswith("Shyam"))    # False

#  split joining
words = text.split(" - ")
print(words)  # ['Radhe', 'krishna ']

joined_text = " & ".join(words)
print(joined_text)  # Radhe & krishna


# count occurrences
print(text.count("a"))  # 2


# capitialize and pattern
print(text.capitalize())  # Radhe - krishna
print(text.title())       # Radhe - Krishna


# isdigit and isalpha and isspace 
print("123".isdigit())  # True
print("abc".isalpha())  # True   
print("123".isspace())



# ⚙️ 7️⃣ Key Notes / Cheatsheet
# | Method                       | Purpose                             | Example                                   |
# | ---------------------------- | ----------------------------------- | ----------------------------------------- |
# | `.strip()`                   | Remove spaces from start & end      | `" hello ".strip()` → `"hello"`           |
# | `.upper()` / `.lower()`      | Convert case                        | `"abc".upper()` → `"ABC"`                 |
# | `.replace(old,new)`          | Replace substring                   | `"abc".replace("a","x")` → `"xbc"`        |
# | `.find(sub)`                 | Find substring index                | `"Python".find("th")` → 2                 |
# | `.split()`                   | Split into list                     | `"a b c".split()` → `['a','b','c']`       |
# | `.join(list)`                | Join list into string               | `"-".join(["a","b"])` → `"a-b"`           |
# | `.count(sub)`                | Count occurrences                   | `"hello".count("l")` → 2                  |
# | `.capitalize()` / `.title()` | Capitalize first letter / all words | `"hello world".title()` → `"Hello World"` |
# | `.isdigit()` / `.isalpha()`  | Check numeric / alphabetic          | `"123".isdigit()` → True                  |
