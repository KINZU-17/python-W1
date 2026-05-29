def count_sublists(list_of_lists):
    count = 0
    for item in list_of_lists:
        if isinstance(item, list):
            count += 1
    print(count)

# Test cases
list1 = [[1, 3], [5, 7], [9, 11], [13, 15, 17]]
list2 = [[2, 4], [[6, 8], [4, 5, 8]], [10, 12, 14]]

count_sublists(list1)
count_sublists(list2)