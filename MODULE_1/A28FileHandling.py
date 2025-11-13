# file = open("example.txt","w")
# file.write("Hello, World!\n")
# file.close()



# with open("example.txt" , "r") as f1:
#     content = f1.read()
#     print(content)



# with open("example.txt" , "a") as f2:
#     f2.write("This is an appended line.\n")
#     f2.close()



# with open("example.txt" , "r") as f3:
#     content2 = f3.read()
#     print(content2)



# 1️⃣ What is File Handling?

# 👉 File handling means reading data from or writing data to files (like .txt, .csv, .json, .xlsx, etc.) using Python.
# In simple terms, it’s how we interact with data stored on your computer.



# 2️⃣ Why We Use It?

# Because in real life, data never comes directly in code — it’s always stored somewhere:
# 📁 Excel files (.csv)
# 📁 Text files (.txt)
# 📁 JSON files (for APIs)
# 📁 Databases



# As a Data Scientist, you’ll always need to:

# Load raw data from files
# Preprocess and clean it
# Save model outputs or predictions back into files



# 3️⃣ Importance in Real-World (ML & Data Science)
# | Stage                | File Handling Role                                   |
# | -------------------- | ---------------------------------------------------- |
# | **Data Collection**  | Reading `.csv` or `.json` data from datasets or APIs |
# | **Data Cleaning**    | Writing cleaned data into new files                  |
# | **Model Training**   | Loading data files for model input                   |
# | **Model Evaluation** | Saving metrics/results to a log file                 |
# | **Deployment**       | Reading/writing configuration or output files        |
