buying = int(input("What price did you buy the oranges for? "))
selling = int(input("What price did you sell the oranges for? "))
 
profit = selling - buying

if selling > buying:
    print("You made a profit of", (profit))
else: print("You made a loss of", (profit))



