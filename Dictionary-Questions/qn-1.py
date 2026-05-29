def merge_dicts(dic1, dic2, dic3):
    result = dic1 | dic2 | dic3
    print(result)

# Test case
dic1 = {1: 10, 2: 20}
dic2 = {3: 30, 4: 40}
dic3 = {5: 50, 6: 60}

merge_dicts(dic1, dic2, dic3)