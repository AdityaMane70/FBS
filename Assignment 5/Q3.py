#  3. Accept no. of passengers from user and per ticket cost. Then accept age of each
# passenger and then calculate total amount to ticket to travel for all of them based on
# following condition :
# a. Children below 12 = 30% discount
# b. Senior citizen (above 59) = 50% discount
# c. Others need to pay full.

n = int(input("Enter the number of passengers:"))

total_cost = 0

i = 1

while i <= n:
    ticket = 0
    cost_of_each_ticket = 7000
    age = int(input("Enter your age:"))
    if age < 12:
        ticket = cost_of_each_ticket * 0.70   # 30% off 
    elif age > 59:
        ticket = cost_of_each_ticket * 0.5    # 50% off
    else:
        ticket = cost_of_each_ticket

    print(f"price of your ticket is {ticket} \n")

    total_cost+=ticket

    i+=1

print(f"\nyour total amount for tickets of {n} peoples is {total_cost}")