def lists_to_dicts(colors, codes):
    result = []
    for name, code in zip(colors, codes):
        result.append({'color_name': name, 'color_code': code})
    print(result)

# Test case
color_names = ["Black", "Red", "Maroon", "Yellow"]
color_codes = ["#000000", "#FF0000", "#800000", "#FFFF00"]

lists_to_dicts(color_names, color_codes)