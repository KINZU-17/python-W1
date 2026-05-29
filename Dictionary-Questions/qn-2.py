def distinct_values(list_of_dicts):
    unique_vals = set()
    
    for d in list_of_dicts:
        unique_vals.update(d.values())
        
    print("Unique Values:", unique_vals)

# Test case
data = [{"V":"S001"}, {"V": "S002"}, {"VI": "S001"}, {"VI": "S005"}, {"VII":"S005"}, {"V":"S009"},{"VIII":"S007"}]
distinct_values(data)