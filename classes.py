# create the list my_classes
my_classes = ["CMP 104", "MTH 154", "ENG101", "BIO 101"]
# copy the list to friends_classes
friends_classes = my_classes.copy()
# add CMP 141 to my_classes
my_classes.append("CMP 141")
# add CMP 115 to friends_classes
friends_classes.append("CMP 115")
# print my classes
print("My classes are:")
for course in my_classes:
    print(course)
# print friends classes
print("My friends classes are:")
for course in friends_classes:
    print(course)