def average_tuple_columns(tuple_of_tuples):
    result = []
    for column in zip(*tuple_of_tuples):
        avg = sum(column) / len(column)
        result.append(avg)
    print(result)

# Test cases
t1 = ((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4))
average_tuple_columns(t1)

t2 = ((1, 1, -5), (30, -15, 56), (81, -60, -39), (-10, 2, 3))
average_tuple_columns(t2)