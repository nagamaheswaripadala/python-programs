try:
    a=78
    b=10
    c=a/b
except ZeroDivisionException:
    print("dividing by zero")
else:
    print(c)
finally:
    print("Programme completed")

