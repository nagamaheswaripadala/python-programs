class A:
    def display(this):
        print("this is class A display function")
class B(A):
    def display(this):
        print("this is class B display function")
objB=B()
objB.displayA()
objB.displayB()
