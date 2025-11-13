# 📘 File Handling
"""
File handling ka matlab hota hai Python me file ke saath kaam karna —
matlab file se data read karna, write karna, aur close karna."""

# Key Functions in File Handling

"""
| Function      | Meaning                             |
| ------------- | ----------------------------------- |
| `open()`      | Opens a file                        |
| `read()`      | Reads data from file                |
| `write()`     | Writes data to file                 |
| `close()`     | Closes the file                     |
| `with open()` | Automatically closes file after use |"""

# File Handling Modes
"""| Mode   | Purpose                             |
| ------ | ----------------------------------- |
| `'r'`  | Read only                           |
| `'w'`  | Write (overwrites existing content) |
| `'a'`  | Append (adds at end)                |
| `'r+'` | Read + Write                        |
| `'w+'` | Write + Read                        |
| `'a+'` | Append + Read                       |
"""
# 📘 Exception Handling

"""Exception handling means catching and handling runtime errors
so your program doesn’t crash suddenly.

Exception handling ka matlab hota hai error aane par program ko crash hone se bachana,
aur user ko ek friendly message dena."""




# reading a file safely 

"""try:
    f1 = open("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A14example.txt","r")
    content = f1.read()
    print(content)
    f1.close()
except FileNotFoundError:
    print("Not exists")
"""



# writting and appending the data
"""try:
    with open("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A14example.txt" , "w") as f1:
        f1.write("new line")
        print("Data written successfully")
except PermissionError:
    print("Not permission")"""