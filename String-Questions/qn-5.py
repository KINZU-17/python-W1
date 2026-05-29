def count_leap_years(year_range_str):
    start, end = year_range_str.split('-')
    
    leap_count = 0
    for year in range(int(start), int(end) + 1):
        if year % 4 == 0:
            leap_count += 1
            
    print(leap_count)

# Test cases
count_leap_years("1981-1991")
count_leap_years("2000-2020") 