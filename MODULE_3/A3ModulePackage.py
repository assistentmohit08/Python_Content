# 
"""A Module is simply a Python file (.py) that contains functions, variables, or classes you can import and use in other files.

A Package is a folder that groups related modules together, containing a special file __init__.py.

Module मतलब — एक Python की फ़ाइल जिसमें functions या classes लिखे होते हैं।

Package मतलब — modules का फ़ोल्डर। जैसे library के shelves में कई किताबें (modules) रखी हों।"""




# 🎯 WHY WE USE THEM
"""When your project grows, putting all code in one file becomes messy.

Modules and packages help:
Make code organized & readable
Allow reuse in multiple projects
Make it easy to maintain & test

जब कोड बड़ा हो जाता है, सब कुछ एक फ़ाइल में रखना गड़बड़ हो जाता है।
Modules & packages से हम कोड को छोटे हिस्सों में बाँट सकते हैं — साफ़-सुथरा और reusable बनाते हैं।"""




# ⏰ WHEN & WHERE TO USE
"""✅ When to use modules

When your program performs multiple different tasks (data loading, processing, visualization).

Separate each task into its own .py file.

✅ When to use packages

When you have multiple related modules — group them in one folder with __init__.py."""





# for practical view see the A4 folder 

# Different ways to import
"""| Syntax                        | Meaning                                | Example                          |
| ----------------------------- | -------------------------------------- | -------------------------------- |
| `import module`               | Import whole module                    | `import math; math.sqrt(9)`      |
| `from module import function` | Import specific function               | `from math import sqrt; sqrt(9)` |
| `from module import *`        | Import everything (⚠️ not recommended) | `from math import *`             |
| `import module as alias`      | Rename for short use                   | `import pandas as pd`            |
"""





# 🔹 What is __init__.py?
"""It tells Python that the folder is a package.
It can be empty or contain initialization code."""




# Summary
"""Module → Python file (.py)
Package → Modules का group (folder with __init__.py)
Import → किसी दूसरे फ़ाइल से use करना
Purpose → Code को reusable और साफ़ बनाना"""