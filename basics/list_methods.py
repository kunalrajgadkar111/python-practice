fruits = ["apple", "banana", "mango"]

fruits.append("orange")
print("After append:", fruits)

fruits.insert(1, "grapes")
print("After insert:", fruits)

fruits.remove("banana")
print("After remove:", fruits)

removed_fruit = fruits.pop()
print("Popped fruit:", removed_fruit)
print("After pop:", fruits)

fruits.sort()
print("Sorted:", fruits)

fruits.reverse()
print("Reversed:", fruits)

print("Count of mango:", fruits.count("mango"))
print("Index of mango:", fruits.index("mango"))


removed_fruit = fruits.pop(1)
print("Popped fruit at index 1:", removed_fruit)
print("After pop at index 1:", fruits)

numbers = [10, 20, 30]

numbers.append([40, 50])
print(numbers)
print(len(numbers))

numbers = [10, 20, 30]

numbers.extend([40, 50])
print(numbers)
print(len(numbers))

numbers = [10, 20, 30]

numbers.append(15)
print("After append:", numbers)

numbers = [10, 20, 30]

numbers.insert(1, 15)
print("After insert:", numbers)
