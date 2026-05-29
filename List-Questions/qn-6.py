def process_numbers(nums):
    rounded_nums = [round(x) for x in nums]
    
    print("Minimum value:", min(rounded_nums))
    print("Maximum value:", max(rounded_nums))
    
    unique_nums = set(rounded_nums)
    multiplied = [x * 5 for x in unique_nums]
    
    multiplied.sort()
    
    print("Result:")
    print(*(multiplied))

# Test case
original_list = [22.4, 4.0, 16.22, 9.1, 11.0, 12.22, 14.2, 5.2, 17.5]
process_numbers(original_list)