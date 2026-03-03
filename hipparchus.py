def addition(num1,num2):
    ans = num1 + num2
    return str(ans)

def subtraction(num1,num2):
    ans = num1 - num2
    return str(ans)

def multiplication(num1,num2):
    ans = num1 * num2
    return str(ans)

def division(num1,num2):
    ans = num1 / num2
    return str(ans)


print("Hello! I'm Hipparchas, want to use my calculator?")
input_from_the_motu_user = input("1.Yes\n2.No\n")



if input_from_the_motu_user == "1" or input_from_the_motu_user == "Yes" or input_from_the_motu_user == "yes":
    print("What do you want to use?\n1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n")
    input_put =  input("Choice:")
    if input_put == "1":
        num1 = int(input("First number:"))
        num2 = int(input("Second number:"))
        print(addition(num1,num2))
    elif input_put == "2":
        num1 = int(input("First number:"))
        num2 = int(input("Second number:"))
        print(subtraction(num1,num2))
    elif input_put == "3":
        num1 = int(input("First number:"))
        num2 = int(input("Second number:"))
        print(multiplication(num1,num2))
    elif input_put == "4":
        num1 = int(input("First number:"))
        num2 = int(input("Second number:"))
        print(division(num1,num2))
        
    else:
        print("invalid input and try again")
elif input_from_the_motu_user == "2" or input_from_the_motu_user == "No" or input_from_the_motu_user == "no":
    print("Okay, see you later!")
else:
    print("error")
    

