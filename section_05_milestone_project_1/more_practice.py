


#add up numbers with a loop without sum function
total = 0
list_of_numbers = input("Enter numbers separated by space: ").split()
for n in list_of_numbers:
    total+=int(n)
print("the sum of given numbers is:",total)