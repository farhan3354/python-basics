data ={"name":"John", "age": 30, "city": "New York"}
print(data["name"])
print(data["age"])

for key in data:
    print("Keys are ",key)

for values in data:
    print(values)

for key,values in data.items():
    print("key are",key,"Values are",values)

data["graduaction"]="2022"
data["age"]=31
print(data)

for key in data:
    print("Keys are ",key)

for values in data:
    print(values)

print(data.get("masks","Not Found"))
data.setdefault("masks","12")
print(data)

data.pop("graduaction")
data.popitem()
data.update({"name":"Mike"})
print(data)

data.update({"name":"Mike","age":32})
print(data)
data.clear()

print(data)

data1 = [
    {"name": "John", "age": 30, "city": "New York"},
    {"name": "Mike", "age": 32, "city": "Los Angeles"}
]

total_age = sum(person["age"] for person in data1)
print(total_age)  

op = [
    {"operation": "add", "value": 10},
    {"operation": "subtract", "value": 5}
]

for person, action in zip(data1, op):
    if action["operation"] == "add":
        person["age"] += action["value"]
    elif action["operation"] == "subtract":
        person["age"] -= action["value"]

print(data1)

combined = {person["name"]: person for person in data1}
print(combined)

con={person["name"]: person["age"] for person in data1 if person["age"] > 30}
print(con) 