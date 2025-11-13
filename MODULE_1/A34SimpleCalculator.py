# simple calculator 

def add(x , y):
    return x + y
def subtract(x , y):
    return x - y
def multiply(x , y):
    return x * y
def divide(x , y):
    if y == 0:
        raise ValueError("Cannot divide by zero.")
    return x / y

print("simple calculator")
print("Select operation. \n1.Add\n2.Subtract\n3.Multiply\n4.Divide")

while True:
    choice = input("Enter choice(1/2/3/4): ")
    if choice in ('1','2','3','4'):
        num1 = float(input("enter 1st number: "))
        num2 = float(input("enter 2nd number: "))
        if choice == '1' :
            print(num1 , '+' , num2 , '=' , add(num1 , num2))
        elif choice == '2' :
            print(num1 , '-' , num2 , '=' , subtract(num1 , num2))
        elif choice == '3' :
            print(num1 , '*' , num2 , '=' , multiply(num1 , num2))
        elif choice == '4' :
            try:
                print(num1 , '/' , num2 , '=' , divide(num1 , num2))
            except ValueError as e:
                print(e)
        next_calculation = input("Let's do next calculation? (yes/no): ")
        if next_calculation.lower() != 'yes':
            break
    else:
        print("Invalid Input")
# End of the simple calculator code