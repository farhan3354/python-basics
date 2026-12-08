def outer():
    global x
    x=10
    print("Outer function called", x)
    def inner():
        x=20
        print("Inner function called", x)
        def inner_inner():
            x=30
            print("Inner inner function called", x)
        inner_inner()
    inner()

outer()
print("Global x:", x)

def outer_with_nonlocal():
    x = 10
    print("Outer function called", x)
    def inner():
        nonlocal x
        x = 20
        print("Inner function called", x)
        def inner_inner():
            nonlocal x
            x = 30
            print("Inner inner function called", x)
        inner_inner()
    inner()
    print("Outer function after inner calls:", x)

outer_with_nonlocal()