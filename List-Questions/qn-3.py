def concat_range(my_list, n):
    result = [f"{char}{i}" for i in range(1, n + 1) for char in my_list]
    print(result)

# Test case
sample_list = ['p', 'q']
concat_range(sample_list, 5)