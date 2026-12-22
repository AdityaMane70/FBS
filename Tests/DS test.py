# 1. A list contains the denominations as follows : 
# D = [2000, 500, 200, 100 , 50, 20, 10, 5] 
# Accept an amount from user and calculate how many 
# minimum number of notes will be needed for that 
# amount. 
D = [2000, 500, 200, 100 , 50, 20, 10, 5]
amount = int(input("Enter your amount :"))
temp = amount
total_notes = 0
for i in D :
    if amount >= i :
        notes = amount // i
        total_notes += notes
        amount = amount % i

        print(f"Number of {i} Rs notes = {notes}")
print(f"Minimum number of notes required for {temp} rs are {total_notes} notes")
if amount != 0:
    print("remaining amount:",amount)

# 2. A teacher came to class with a large box tokhat has 
# several coins. Each coin has a number printed on it. 
# Before coming to class, she ensured that All  the 
# numbers occur an Even number of times. However, 
# while coming to the class, one coin fell down and got 
# lost. She wants to find out the number on the missing 
# coin. 
# Inputs:  
# The original number of coins and the actual 
# number on each of the coins, separated by spaces. 
# Output: The number on the missing coin 
# Sample Input: 8 
# 5 7 2 7 5 2 5 
# Sample Output:  5 

# 3. A list contains sublist with Emp information as follows : 
# Data = [[101,”Seema”,45000],[340,”Rajani”,13000], 
# [210,”Tannu”,14000],[320,”Suresh”,35000]] 
# Write a program to sort the list based on salary.

Data = [[101,"Seema",45000],
        [340,"Rajani",13000],
        [210,"Tannu",14000],
        [320,"Suresh",35000]] 
for i in range(0,len(Data)) :
    for j in range(0,len(Data)-1-i) :
        if Data[j][2] > Data[j+1][2] :
            Data[j],Data[j+1] = Data[j+1],Data[j]
print(f"After sorting employee data according to their salary new data is {Data}")

# 4. There is a list with some numbers. Create a new 
# dictionary using this list in such a way that key is 
# number and value is frequency of occurrence of that 
# number in list. 
li = [1,2,3,4,5,1,1,2,4,3,4,2,1,5,5,3]
dicto =  {}
for i in range(0,len(li)) :
    count = 1 
    if li[i] not in dicto :
        for j in range(i+1,len(li)) :
            if li[j] == li[i]:
                count += 1
        dicto[li[i]] = count
print(dicto)
