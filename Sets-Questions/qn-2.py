def add_to_set(my_set):
    my_set.add("Orange")
    
    my_set.update(["Grapes", "Mango"])
    
    print(my_set)

# Test case
fruits = {"Apple", "Banana"}
add_to_set(fruits)