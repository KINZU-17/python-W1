def move_zeros(nums):
    no_zeros = [x for x in nums if x != 0]
    
    zero_count = nums.count(0)
    
    result = no_zeros + [0] * zero_count
    print(result)

# Test case
original = [3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]
move_zeros(original)