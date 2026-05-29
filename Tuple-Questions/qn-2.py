def remove_empty_tuples(data_list):
    result = [t for t in data_list if t]
    print(result)

# Test case
sample_list = [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d')]
remove_empty_tuples(sample_list)