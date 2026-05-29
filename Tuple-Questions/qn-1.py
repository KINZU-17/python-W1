def replace_last_value(tuple_list, new_value):
    # Slice up to the last element, then add the new value
    result = [t[:-1] + (new_value,) for t in tuple_list]
    print(result)

# Test case
sample_data = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
replace_last_value(sample_data, 100)