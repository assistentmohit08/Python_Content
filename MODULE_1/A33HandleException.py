# BEGINNER LEVEL
# 1️⃣ Handle Division by Zero

# Concept: Prevent program from crashing when dividing by zero.

# Intuition:
# If denominator = 0 → exception occurs → catch it.

# Code:

# try:
#     a = int(input("Enter numerator: "))
#     b = int(input("Enter denominator: "))
#     result = a / b
# except ZeroDivisionError:
#     print("❌ Cannot divide by zero.")
# else:
#     print("✅ Division successful:", result)
# finally:
#     print("🔚 Program ended.")


# Tracing:

# Input a=10, b=0 → ZeroDivisionError → prints ❌ message

# Input a=10, b=2 → Division successful ✅ 5.0

# Finally always prints

# Output Example:

# Enter numerator: 10
# Enter denominator: 0
# ❌ Cannot divide by zero.
# 🔚 Program ended.

# 2️⃣ Handle Invalid User Input

# Concept: Catch ValueError when user enters text instead of number.

# Code:

# try:
#     num = int(input("Enter a number: "))
#     print("You entered:", num)
# except ValueError:
#     print("❌ Invalid input! Enter a number.")


# Tracing:

# Input "abc" → ValueError → prints error

# Input "10" → Success → prints 10

# Output Example:

# Enter a number: abc
# ❌ Invalid input! Enter a number.

# 3️⃣ Open a file and handle FileNotFoundError

# Code:

# try:
#     f = open("sample.txt", "r")
#     content = f.read()
#     print(content)
# except FileNotFoundError:
#     print("❌ File not found!")
# finally:
#     print("🔚 Done trying to open file.")


# Tracing:

# File exists → prints content

# File missing → prints ❌ message

# Output Example:

# ❌ File not found!
# 🔚 Done trying to open file.

# INTERMEDIATE LEVEL
# 4️⃣ List of numbers → print reciprocals (handle zero & non-numeric)

# Code:

# nums = ["10", "0", "abc", "5"]

# for n in nums:
#     try:
#         val = int(n)
#         print(f"Reciprocal of {val}:", 1/val)
#     except ZeroDivisionError:
#         print(f"❌ Cannot take reciprocal of zero ({n})")
#     except ValueError:
#         print(f"❌ Invalid number ({n})")


# Tracing:

# "10" → 1/10 = 0.1

# "0" → ZeroDivisionError → prints ❌

# "abc" → ValueError → prints ❌

# "5" → 1/5 = 0.2

# Output Example:

# Reciprocal of 10: 0.1
# ❌ Cannot take reciprocal of zero (0)
# ❌ Invalid number (abc)
# Reciprocal of 5: 0.2

# 5️⃣ Raise Exception if age < 18

# Code:

# age = int(input("Enter your age: "))

# try:
#     if age < 18:
#         raise ValueError("Age must be 18 or above.")
#     print("✅ Age valid.")
# except ValueError as e:
#     print(f"❌ {e}")


# Tracing:

# Input 16 → raise ValueError → prints ❌

# Input 20 → ✅ Age valid

# Output Example:

# Enter your age: 16
# ❌ Age must be 18 or above.

# 6️⃣ Use else and finally in file processing

# Code:

# try:
#     f = open("data.txt", "r")
#     content = f.read()
# except FileNotFoundError:
#     print("❌ File not found!")
# else:
#     print("✅ File read successfully!")
#     print(content)
# finally:
#     print("🔚 File processing done.")


# Tracing:

# File exists → else runs → prints content → finally runs

# File missing → except runs → finally runs

# ADVANCED LEVEL (Data Science Context)
# 7️⃣ Load multiple CSVs gracefully

# Code:

# import pandas as pd
# import os

# files = ["train.csv", "test.csv", "missing.csv"]

# for file in files:
#     try:
#         if not os.path.exists(file):
#             raise FileNotFoundError(f"{file} not found.")
#         df = pd.read_csv(file)
#         print(f"✅ Loaded {file} with {len(df)} rows")
#     except FileNotFoundError as e:
#         print(f"⚠️ {e}")
#     except pd.errors.EmptyDataError:
#         print(f"⚠️ {file} is empty.")
#     finally:
#         print("----------")


# Use-case: Data pipelines for ML — missing/corrupt files handled without crashing.

# 8️⃣ Wrap model training in try-except (empty dataset / shape mismatch)

# Code:

# import numpy as np
# from sklearn.linear_model import LinearRegression

# X = np.array([[1,2],[3,4]])  # Example
# y = np.array([])              # Empty array to simulate error

# try:
#     if X.size == 0 or y.size == 0:
#         raise ValueError("Training data is empty.")
#     model = LinearRegression()
#     model.fit(X, y)
# except ValueError as e:
#     print(f"❌ {e}")
# except Exception as e:
#     print(f"⚠️ Training error: {e}")
# else:
#     print("✅ Model trained successfully")


# Use-case: Prevent ML model training from crashing in pipelines.

# 9️⃣ Logging exceptions to a file

# Code:

# import logging

# logging.basicConfig(filename="error_log.txt", level=logging.ERROR)

# try:
#     num = int(input("Enter a number: "))
#     print(10 / num)
# except Exception as e:
#     logging.error("Exception occurred", exc_info=True)
#     print("❌ An error occurred. Check error_log.txt for details.")


# Output:

# Console → ❌ An error occurred

# File error_log.txt → detailed traceback logged

# Use-case: Production ML systems — log errors without interrupting workflow.

# ✅ Summary Table

# Level	Task	Exception	Use-case (DS/ML)
# Beginner	Division	ZeroDivisionError	Safe calculations
# Beginner	User input	ValueError	Data validation
# Beginner	File open	FileNotFoundError	Loading datasets
# Intermediate	Reciprocal	ZeroDivisionError, ValueError	Data transformation
# Intermediate	Age check	raise ValueError	Data validation
# Intermediate	File with else/finally	FileNotFoundError	Safe file processing
# Advanced	Load multiple CSV	FileNotFoundError, EmptyDataError	ML pipeline
# Advanced	Model training	ValueError, Exception	Prevent training crash
# Advanced	Logging	Any exception	Production pipeline