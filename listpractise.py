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