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