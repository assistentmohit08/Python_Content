# 👉 Exception Handling in Python means dealing with errors that happen during program execution — so your program doesn’t crash suddenly.

# Errors are of two types:

# Syntax errors → mistakes in code writing (detected before running)

# Runtime errors (exceptions) → occur while running (like dividing by zero, missing file, etc.)




# 2️⃣ Why We Use It?

# Without exception handling, if any error occurs, the whole program stops.
# But with it — we can handle the error gracefully and continue running.
# ✅ Helps you build robust programs.
# ✅ Essential for data handling, ML pipelines, and production systems (where data or files may fail sometimes).




# 3️⃣ Importance (Especially for Data Science & ML)
# | Situation                | Exception Handling Use                                      |
# | ------------------------ | ----------------------------------------------------------- |
# | **File Handling**        | When a file doesn’t exist → handle with `FileNotFoundError` |
# | **Data Loading**         | CSV has missing or corrupt rows                             |
# | **Model Training**       | Training might stop due to shape mismatch                   |
# | **API Calls / Scraping** | Network errors, missing data                                |
# | **Automation**           | To continue running the pipeline even if one step fails     |




# 4️⃣ Proper Intuition

# Think of exception handling like this:
# 📘 Suppose you’re performing 10 tasks in a project.
# If one fails, you don’t stop the entire project —
# you just catch the problem, note it, and move on.



# Python provides keywords:

# | Keyword   | Meaning                                   |
# | --------- | ----------------------------------------- |
# | `try`     | Code that may cause an error              |
# | `except`  | Code to handle that error                 |
# | `else`    | Executes if no error occurs               |
# | `finally` | Executes whether or not there is an error |
