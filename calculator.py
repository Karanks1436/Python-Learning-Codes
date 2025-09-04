first=input("Enter First Number: ")
operator=input("Choose the Operation(+,-,/,*,%): ")
second=input("Enter Secons Number: ")
first=int(first)
second=int(second)
if operator=="+":
    print(first+second)
elif operator=="-":
    print(first-second)
elif operator=="*":
    print(first*second)
elif operator=="/":
    print(first/second)
elif operator=="%":
    print(first%second)
else:
    print("Invalid Operation")