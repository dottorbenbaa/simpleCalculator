print("Select an operation to perform:")
print("1 Add")
print("2 Subtract")
print("3 Multiply")
print("4 Division")

operation = input()

if operation == "1":
    num1= input("Enter first number: ")  #input will be a string so 
    num2= input("Enter second number: ") #we do type casting to int
    if (num1.isnumeric() and num2.isnumeric()):
        sum = int(num1) + int(num2)
        print("The sum of the two numbers is: " + str(sum))
    else:
        print ("Type a vaild number!")
elif operation == "2":
    num1= input("Enter first number: ")
    num2= input("Enter second number: ")
    if (num1.isnumeric() and num2.isnumeric()):
        sub = int(num1) - int(num2)
        print("the difference between the two numbers is: " + str(sub))
    else:
        print ("Type a vaild number!")
elif operation == "3":
    num1= input("Enter first number: ")  
    num2= input("Enter second number: ")
    if (num1.isnumeric() and num2.isnumeric()):
        product = int(num1) * int(num2)
        print("the product of the two numbers is: " + str(product))
    else:
        print ("Type a vaild number!")
elif operation == "4":
    num1= input("Enter first number: ")  
    num2= input("Enter second number: ")
    if (num1.isnumeric() and num2.isnumeric()):
        res = int(num1) / int(num2)
        print("the result of the division is: " + str(res))
    else:
        print ("Type a vaild number!")
else:
    print("please enter a valid operation from 1 to 4") 