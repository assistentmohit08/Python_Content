"""🎯 Goal:
To build a tool that can read a CSV file, analyze its contents (like column names, number of rows, basic stats), and give you a neat summary — just like a mini version of what Pandas or Excel summary does.

🧩 Step 1: Understanding the Problem
What they want

We have a .csv file (like sales.csv, students.csv, or data.csv).
We want a program that will:
1️⃣ Open the file
2️⃣ Count rows and columns
3️⃣ Print column names
4️⃣ Give some statistics (like min, max, average if numeric)
5️⃣ Handle errors if file not found or format incorrect"""



# 🧠 Step 2: Plan / Approach
"""| Step | Task                         | Concept Used                       |
| ---- | ---------------------------- | ---------------------------------- |
| 1    | Ask user for file name       | Input handling                     |
| 2    | Open file safely             | File handling + Exception handling |
| 3    | Read CSV file                | `csv` module                       |
| 4    | Get column headers           | CSV reader                         |
| 5    | Count total rows and columns | Loops                              |
| 6    | Analyze numeric columns      | Type conversion, math              |
| 7    | Display results neatly       | Print formatting                   |
| 8    | Handle errors                | `try-except` block                 |
"""

"""
import csv

def analyze_csv(filename):
    try:
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            header = next(reader)
            print("📁 File opened successfully!")
            print("Column names:", header)

            rows = list(reader)
            print("Total Rows:", len(rows))
            print("Total Columns:", len(header))
            
    except FileNotFoundError:
        print("❌ Error: File not found!")
    except Exception as e:
        print("⚠️ Something went wrong:", e)


analyze_csv("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A36Sales.csv")"""


import csv

def analyze_csv(filename):
    try:
        with open(filename, 'r') as file:
            reader = csv.DictReader(file)
            rows = list(reader)

            print("📊 Columns:", reader.fieldnames)
            print("Total Rows:", len(rows))

            for col in reader.fieldnames:
                try:
                    nums = [float(row[col]) for row in rows if row[col].replace('.', '', 1).isdigit()]
                    if nums:
                        print(f"\n🔹 {col} Statistics:")
                        print(f"   ➤ Count: {len(nums)}")
                        print(f"   ➤ Min: {min(nums)}")
                        print(f"   ➤ Max: {max(nums)}")
                        print(f"   ➤ Average: {sum(nums)/len(nums):.2f}")
                except:
                    pass

    except FileNotFoundError:
        print("❌ Error: File not found!")
    except Exception as e:
        print("⚠️ Something went wrong:", e)
        
analyze_csv("E:/TECHNICAL/PYTHHON/COURSE PYTHON/MODULE_2/A36Sales.csv")