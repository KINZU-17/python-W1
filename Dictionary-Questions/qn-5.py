def filter_dict(records):
    filtered = {name: score for name, score in records.items() if score > 170}
    print(filtered)

# Test case
original_dict = {'Cierra Vega': 175, 'Alden Cantrell': 180, 'Kierra Gentry': 165, 'Pierre Cox': 190}
filter_dict(original_dict)