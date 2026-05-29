def tuple_to_integer(tup):
    # Convert numbers to strings, join them, then convert the whole thing to an int
    result = int("".join(str(num) for num in tup))
    print(result)

# Test cases
tuple_to_integer((1, 2, 3))
tuple_to_integer((10, 20, 40, 5, 70))