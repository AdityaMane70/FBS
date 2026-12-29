# example 3 - ritht-angled triangle of A,B,C,D,E

for i in range(1,6):
    for j in range(1,i+1):
        print(chr(64+j),end=" ")         # chr(64+j) convert number to uper case letter 65=A,66=B etc
    print()