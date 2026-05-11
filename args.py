def add_numbers(*args):
    total=0
    for num in args:
        if isinstance(num,(int,float)):
            total+=num
        else:
            raise ValueError(f,"Invalid type:{num} (must be int or float)")
    return total    
print(add_numbers(2,3,5))
print(add_numbers(1,2,3,4,5))
