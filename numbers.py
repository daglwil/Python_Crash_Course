for value in range(1,5):
	print(value)
numbers = list(range(1,6))
print(numbers)
squares = []
for value in range (1,11):
	squares.append(value**2)
print(squares)
cubes = [value**3 for value in range(1,11)]
print(cubes)
max(cubes)
min(cubes)
sum(cubes + squares)
