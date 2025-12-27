# create the list called team
team = ["olivia", "sam", "lexi", "grace", "allison"]
# print the list to verify
print(list)
# loop through the first three names using slicing
for name in team [:3]:
    print(name)
# loop print only middle player
middle = len(name) //2
for i in range(middle -1, middle +2):
    print(name[i])
# using a for loop to print the last three names
for name in team[-3:]:
    print(name)