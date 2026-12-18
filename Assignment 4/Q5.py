5. # WAP to print Fibonacci series upto n.
n = int(input("enter how many fibonacci number you want:"))
a = -1
b = 1
for i in range (1,n+1):
    c = a + b
    print(c,end=" ")
    a = b
    b = c

