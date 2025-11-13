try:
    a = int(input("Enter numerator: "))
    b = int(input("Enter denominator: "))
    result = a / b
except ZeroDivisionError:
    print("❌ Cannot divide by zero.")
else:
    print("✅ Division successful:", result)
finally:
    print("🔚 Program ended.")





# Example 2: Multiple Exceptions

# try:
#     f = open("data.csv", "r")
#     num = int(input("Enter number: "))
#     print(10 / num)
# except FileNotFoundError:
#     print("File not found!")
# except ValueError:
#     print("Invalid number!")
# except ZeroDivisionError:
#     print("You can't divide by zero!")
# else:
#     print("All tasks successful!")
# finally:
#     print("End of program.")
