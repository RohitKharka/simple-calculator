#simple-calculator
num1=float(input("enter the first number:"))
operator=input("enter the operator,+,-,*,%,/,//:")
num2=float(input("enter the second number:"))

if operator=="+":
    print("result:",num1+num2)
elif operator=="-":
    print("result:",num1-num2)
elif operator=="*":
    print("result:",num1*num2)
elif operator=="%":
    print("result:",(num1*num2)/100)
elif operator=="/":
    if num2!=0:
        print("result:",num1/num2)
    else:
        print("cannot divide by zero")
elif operator=="//":
    if num2!=0:
        print("result:",num1//num2)
    else:
        print("cannot divide by zero")

