def list_difference(list1, list2):
    diff = [item for item in list1 if item not in list2]
    print(diff)

# Test case
l1 = [1, 2, 3, 4, 5]
l2 = [3, 4, 5, 6, 7]
list_difference(l1, l2)