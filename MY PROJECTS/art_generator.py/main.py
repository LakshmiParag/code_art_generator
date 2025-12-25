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



    


