x=input("Enter the number:")
print(x)

s=int(input("Enter a number:"))
g=int(input("Enter a number:"))
print("S+g=",s+g)

g=str(input("Enter a string:"))
print("g=",g)

d=str(input("Enter a string:"))
print(f"d input is {d}")
print("d=",d)

print("String concatenation: ",g+d)

h=float(input("Enter a float number:"))
print("h=",h)

choice = int(input("Enter a number (0 to exit):"))
while choice != 0:
    print("You entered:", choice)
    choice = int(input("Enter a number (0 to exit):"))
    if choice == 0:
        print("Exiting the loop.")
        break
    elif choice < 0:
        print("Negative number entered.")
        if choice % 2 == 0:
            print("Even number entered.")
        else:
            print("Odd number entered.")
    elif choice > 0:
        print("Positive number entered.")
        if choice % 2 == 0:
            print("Even number entered.")
        elif choice % 2 != 0:
            print("Odd number entered.")