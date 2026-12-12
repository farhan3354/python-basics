fruits=["Apple","Banana","Cherry","Date"]
fru=["orange","Blue"]
print(fruits)

fruits[0]
fruits[1]
fruits[2]="Blueberry"
fruits[3]="Elderberry"

print(fruits)

fruits.append("Fig")
print(fruits)

fruits.insert(0, "Grape")
print(fruits)

fruits.remove("Banana")
print(fruits)

fruits.pop(1)
print(fruits)

fruits.sort()
print(fruits)

fruits.reverse()
print(fruits)

fruits.clear()
print(fruits)

fruits=["Apple","Banana","Cherry","Date"]
for fruit in fruits:
    print(fruit)



fruits.extend(fru)
print(fruits)

zipfixed=zip(fruits,fru)
print(list(zipfixed))

print(dict(zip(fruits,fru)))
print(fruits.index("Cherry"))

x=fruits.count("Apple")
print(x)

x=[x for x in fruits if "y" in x]
print(x)

x=[x for x in fruits if x.startswith("B")]
print(x)

x=[x for x in fruits if x.endswith("e")]
print(x)

xjoin=",".join(fruits)
print(xjoin)

slslipit=xjoin.split(",")
print(slslipit)

x=[x for x in fruits if len(x)>5]
print(x)

xs=x[0:2]
print(xs)

x=x[2:4]
print(x)

sd=[s for s in fruits if s[-1] == 'e']
print(sd)

list1 = [1, 2, 3,34,23,12,45,56,67,89,45,67,78,90]
print(list1[2:7:1])

print(list1[::2])
print(list1[::-1])
print(list1[::3])
 
numbers = [1, 2, 3, 4, 5]
squares = []

for num in numbers:
    squares.append(num ** 2)

print(squares)

numbers = [1, 2, 3, 4, 5]

squares = [num ** 2 for num in numbers]

print(squares)