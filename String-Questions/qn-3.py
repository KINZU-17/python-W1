def remove_duplicates(string):
    result = ""

    for char in string:
        if char not in result:
            result += char
    print(result)

# Test case
remove_duplicates("hello world")  # Output: "helo wrd"