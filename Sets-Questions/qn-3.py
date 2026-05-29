def remove_from_set(my_set):
    my_set.remove("Apple")
    
    my_set.discard("Pear")
    
    print(my_set)

# Test case
fruits = {"Apple", "Banana", "Cherry"}
remove_from_set(fruits)