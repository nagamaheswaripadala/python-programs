'''try:
    a=78
    b=0
    c=a/b
except ZeroDivisionException:
    print("dividing by zero")
else:
    print(c)
finally:
    print("Programme completed")'''

#value error
'''try:
    a=int("ten")
except ValueError:
    print("given numbers only")
else:
    print(a)
finally:
    print("programme completed")'''

#type error
'''try:
    a=12+"10"
except TypeError:
    print("given correct data types")
else:
    print(a)
finally:
    print("programme completed")'''

#catch multiple exception(value,type,index errors will arise)
'''try:
    l=[90,"ten",40]
    a=l[0]+int(l[1])
except (ValueError,TypeError) as e:
    print("Error",e)
except IndexError:
    print("index out of range")'''

