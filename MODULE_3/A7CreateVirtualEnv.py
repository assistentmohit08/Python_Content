# ⚙️ STEP-BY-STEP (How to Create and Use)

# 🔹 Step 1 — Create a Virtual Environment

"""Open your terminal or command prompt:

python -m venv env
Here:

python -m venv → means use the venv module to create an environment

env → is the name of your virtual environment folder (you can name it anything)"""
# ✅ This creates a folder like:
"""project/
   ├── env/
   ├── main.py
"""



# 🔹 Step 2 — Activate the Environment
"""🪟 On Windows:
env\Scripts\activate
"""



# Step 3 — Install Libraries Locally
"""Now, when you install something, it stays inside the env, not global.

pip install requests pandas matplotlib"""


# 🔹 Step 4 — Check Installed Packages./

"""pip list
"""


# 🔹 Step 6 — Install from Requirements (for others)
"""Anyone (or you on another computer) can recreate the same environment by running:

pip install -r requirements.txt

This installs exactly the same versions.
So your project becomes reproducible and stable.
"""


# Step 7 — Deactivate the Environment

"""When done working:

deactivate

It returns to normal Python environment."""



# ⚡ Command Summary
"""| Task                      | Command                           |
| ------------------------- | --------------------------------- |
| Create environment        | `python -m venv env`              |
| Activate (Windows)        | `env\Scripts\activate`            |
| Activate (Linux/Mac)      | `source env/bin/activate`         |
| Install package           | `pip install package_name`        |
| Show installed packages   | `pip list`                        |
| Freeze requirements       | `pip freeze > requirements.txt`   |
| Install from requirements | `pip install -r requirements.txt` |
| Deactivate                | `deactivate`                      |
"""