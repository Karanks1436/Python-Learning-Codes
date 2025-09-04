age=input("Enter your Age: ")

if int(age)>=18:
    print("You are Adult")
elif int(age)<18 and int(age)>10:
    print("You are Teenager")
else:
    print("You are Child")