myiterator = (x for x in range(10) if x % 2 == 0)
print(myiterator)
for i in myiterator:
    print(i)

string_iterator = iter("Hello")
print(string_iterator)
for i in string_iterator:
    print(i)

string_iter = iter(["Hello","World", "Python","Iterator"])
print(next(string_iter))
print(next(string_iter))
print(next(string_iter))
print(next(string_iter))
# print(next(string_iter))  # This will raise StopIteration since there are no more items

