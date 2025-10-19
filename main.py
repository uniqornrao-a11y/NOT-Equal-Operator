#Write a program to check the application of not equal operator
num1=int(input("Enter a number: "))
num2=int(input("Enter a number: "))
answer=num1+num2
user_answer=int(input(f"What is {num1}+{num2}: "))
if user_answer!=answer:
    print("You are wrong!")
else:
    print("YOu are correct!")