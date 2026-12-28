# 6. Write a program to print first n prime numbers.

n = int(input("enter how many prime numbes you want:"))
count = 0
num = 2 

while count < n:
    if num > 1:
        for i in range(2,num):
            if num % i == 0:
                break
        else:
            print(num)
            count += 1
    num+=1