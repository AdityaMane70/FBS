# 1. Write a program to prompt user to enter userid and password. If Id and
# password is incorrect give him chance to re-enter the credentials. Let him try 3
# times. After that program to terminate.

user_name = input("enter user name (only alphabates):")
passward = int(input("enter passward:"))

n = 1
while n <= 3:
    user = input("enter user name:")
    pas = int(input("enter passward:"))
    
    if user == user_name and pas == passward:
        print("login succesful")
    else:
        print("try again")
    n += 1

print("Failed to login ,you completed 3 try attempts")