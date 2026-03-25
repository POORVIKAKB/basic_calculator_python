while True:
 num1 = float(input("Enter first number: "))
 op = input("Enter operator(+,-,*,/): ")
 num2 = float(input("Enter second number: "))
 
 if op == "+" :
    print(" Result: ", num1 + num2)
 elif op == "-" :
    print(" Result: ", num1 - num2)
 elif op == "*" :
    print(" Result: ", num1 * num2)
 elif op == "/" :
    if num2 != 0:
       print(" Result: ", num1 / num2)
    else:
       print(" Error: Division by zero ")
 else:
    print( "Invalid operator" )

 #Ask user to continue
 choice= input(" DO YOU WANT TO CONTINUE CALCULATION? (YES/NO) : ")

 if choice.upper() != "YES" :
    print(" Calculator stopped. ")
    break
