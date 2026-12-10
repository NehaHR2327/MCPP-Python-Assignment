import mymath
while True:
    print("\n---MY MATH PROGRAM---")
    print("1.Factorial")
    print("2.Check Prime Number")
    print("3.Reverse Number")
    print("4.Exit")
    choice=input("Enter your choice:")
    if choice=="4":
        print("Program ended.")
        break
    elif choice=="1":
        num=int(input("Enter a number:"))
        print("Factorial =",mymath.factorial(num))
    elif choice=="2":
        num=int(input("Enter a number:"))
        if mymath.is_prime(num):
            print(num,"is a prime number")
        else:
            print(num,"is a not a prime number")
    elif choice=="3":
        num=int(input("Enter a number:"))
        print("Reversed number=",mymath.reverse_number(num))
    else:
        print("Invalid choice.Try again.")
# This is the main program that executes and manages the different functions.

