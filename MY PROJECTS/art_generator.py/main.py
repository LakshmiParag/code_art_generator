#Square Pattern
def square_pattern(size, symbol="*"):
    for i in range(size):
        print(symbol * size)

square_pattern(4)

#Triangle Pattern 
def triangle_pattern(size, symbol="*"):
    for i in range(1, size + 1):
        print(symbol * i)

triangle_pattern(5)

#Diamond Pattern
def diamond_pattern(size, symbol="*"):
    # top half
    for i in range(size):
        spaces = " " * (size - i - 1)
        stars = symbol * (2 * i + 1)
        print(spaces + stars)

    # bottom half
    for i in range(size - 2, -1, -1):
        spaces = " " * (size - i - 1)
        stars = symbol * (2 * i + 1)
        print(spaces + stars)


diamond_pattern(5)




    


