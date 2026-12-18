# 12. Write a program to check if given number is Armstrong number or not.  
# (Hint : 153 = 1*1*1 + 5*5*5 + 3*3*3 , 1634 = 1*1*1*1 + 6*6*6*6 + 3*3*3*3 +  
# 4*4*4*4)

# armstrong number - it is an number who's sum of its indivisual digit raise 
# to power of number of digits is equal to the actual number 
n = int(input("enter an number to be tested:"))
num = n
count = 0
sum = 0

while n > 0:
    count += 1
    n = n // 10

n = num 

while n > 0:
    digit = n % 10 
    sum += digit ** count
    n = n // 10

if sum == num:
    print(f"{num} is an armstrong number ")
else:
    print(f"{num} is not an armstrong number")