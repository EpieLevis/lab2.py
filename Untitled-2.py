trucks = ["ford", "dodge", "chevy"]
print (trucks)
# print statement using index numbers
print(f"0: I would like to own a {trucks[0]}.")
print(f"1: I would like to own a {trucks[1]}.")
print(f"2: I would like to own a {trucks[2]}.")
print("_" * 20)
# step2 use .append() to add Toyota
trucks.append('toyota')
print("\nlist after .append(): {trucks}")
print(trucks)
# step3 use .insert() to add GMC at position 1
trucks.insert(1, 'gmc')
print("\nlist after .insert(): {trucks}")
print(trucks)
# step4 use len() to find the number of trucks
num = len(trucks)
print(f"\nThere are {num} trucks in my list.")
# step5 print all items in the list
print("\nFinal list in original order:")
for truck in trucks:
    print(truck)
print("\nList in alphabetical order:")
print(sorted(trucks))
print("\nOriginal list in original order:")
print(trucks)
# step6 use sort() to sort alphabetically
trucks.sort()
print("\nSorted alphabetically:", trucks)
# step7 use sort() to reverse alphabetically
trucks.sort(reverse=True)
print("sorted reverse alphabetically:", trucks)
# step8 use del to delete Toyota
del trucks[0]
print("\nAfter deleting Toyota:", trucks)
# step9 use pop() to remove GMC
popped_truck = trucks.pop(1)
print("After popping GMC:", trucks)
print(f"I already owned a {popped_truck} truck.")
# step10 use remove() to remove Chevy
trucks.remove("chevy")
print("After removing Chevy:", trucks)
