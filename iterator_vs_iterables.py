# Iterator VS Iterables:
numbers = [1,2,3,4]  # iterables
squares = map(lambda a: a**2, numbers) # iterators

for i in numbers:
    print(i)

for i in squares:
    print(i)

iter_numbers = iter(numbers)
print(next(iter_numbers))
print(next(iter_numbers))
print(next(iter_numbers))
print(next(iter_numbers))

iter_squares = next(squares)
iter_squares = next(squares)
print(iter_squares)
print(iter_squares)