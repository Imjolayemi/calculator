""" Basic Arithmetic Caculation in Mathematics"""
print(__doc__)

def basicCal(): #initialization of a function

    print("1- kindly press one(1) if you want to carry out Addition(+) operation.\n")
    print("2- kindly press two(2) if you want to carry out Subration(-) operation.\n")
    print("3- kindly press three(3) if you want to carry out Multiplication(*) operation.\n")
    print("4- kindly press four(4) if you want to carry out Division(/) operation")
    print("5- kindly press five(5) if you want to carry out power (x to the power of y) operation.\n")
    print("6- kindly press six(6) if you want to carry out Square-root operation.\n")
    print("7- kindly press seven(7) to exit.\n")

    choice = input("Which operation did you want to carry out from the listed Above operations 1-7?   ")

    firstNum = float(input("Enter the First Number:  "))
    secondNum = float(input("Enter the Second Number:  "))

    if choice == "1":
        
        result = firstNum + secondNum
        print(f"Your Answer is {result} \n")

    elif choice == "2":
        result = firstNum - secondNum
        print(f"Your Answer is {result} \n")

    elif choice == "3":
        result = firstNum * secondNum
        print(f"Your Answer is {result} \n")

    elif choice == "4":
        result = firstNum / secondNum
        print(f"Your Answer is {result} \n")

    elif choice == "5":
        result = 1
        a = 0
        while a < secondNum:
            result *= firstNum
            a += 1

        print(f"{firstNum} exponential {secondNum} is: {result} \n")

    else:
        exit


basicCal()


    
        