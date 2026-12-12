class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

    def birthday(self):
        self.age += 1
        print(f"Happy Birthday! {self.name} is now {self.age} years old.")

    def __str__(self):
        return f"Person(name='{self.name}', age={self.age})"
    def __repr__(self):
        return f"Person(name='{self.name}', age={self.age})"
    def __eq__(self, other):
        if isinstance(other, Person):
            return self.name == other.name and self.age == other.age
        return False
    def __lt__(self, other):
        if isinstance(other, Person):
            return self.age < other.age
        return NotImplemented
    def __gt__(self, other):
        if isinstance(other, Person):
            return self.age > other.age
        return NotImplemented
    def __le__(self, other):
        if isinstance(other, Person):
            return self.age <= other.age
        return NotImplemented
    def __ge__(self, other):
        if isinstance(other, Person):
            return self.age >= other.age
        return NotImplemented
    def __ne__(self, other):
        if isinstance(other, Person):
            return self.name != other.name or self.age != other.age
        return NotImplemented
    def __len__(self):
        return len(self.name)

person1 = Person("Alice", 30)
person2 = Person("Bob", 25)
person3 = Person("Ali", 30)

print(person1)
print(person2)
print(person3)

person1.introduce()
person2.birthday()

person3.birthday()
person3.introduce()


class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student1 = Student("Ali", 21)

student1.display()