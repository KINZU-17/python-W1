def sort_by_float(item_list):
    result = sorted(item_list, key=lambda x: float(x[1]), reverse=True)
    print(result)

# Test case
sample_items = [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]
sort_by_float(sample_items)