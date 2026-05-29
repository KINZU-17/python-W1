def square_list():
    squares = [i**2 for i in range(1, 31)]
    
    print("First 5:", squares[:5])
    print("Last 5:", squares[-5:])

# Run the program
square_list()