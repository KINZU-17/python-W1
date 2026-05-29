def sum_tuples(list_of_tuples):
    result = [sum(t) for t in list_of_tuples]
    print(result)

# Test cases
sum_tuples([(1, 2), (2, 3), (3, 4)])

sum_tuples([(1, 2, 6), (2, 3, -6), (3, 4), (2, 2, 2, 2)])