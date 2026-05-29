def combine_counters(d1, d2):
    from collections import Counter
    result = Counter(d1) + Counter(d2)
    print(result)

# Test case
d1 = {'a': 100, 'b': 200, 'c':300}
d2 = {'a': 300, 'b': 200, 'd':400}

combine_counters(d1, d2)