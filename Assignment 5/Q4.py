# 4. WAP to print Armstrong number within a given range
start = int(input("Enter starting range: "))
end = int(input("Enter ending range: "))

for num in range(start, end + 1):
    temp = num
    sum = 0
    power = len(str(num))

    while temp > 0:
        digit = temp % 10
        sum = sum + digit ** power
        temp = temp // 10

    if sum == num:
        print(num)