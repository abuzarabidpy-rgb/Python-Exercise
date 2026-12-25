# Advanced_sort_function:

# List:
fruits = ['mangos', 'grapes', 'apples']
fruits.sort()
print(fruits)

# Tuple:
fruits2 = ('mangos', 'grapes', 'apples')
print(sorted(fruits2))

# Set:
fruits3 = {'mangos', 'grapes', 'apples'}
print(sorted(fruits3))

Moter_bikes = [
    {'model': 'Yamaha', 'price' : 8400},
    {'model': 'Honda', 'price' : 50000},
    {'model': 'Harley', 'price' : 35000},
    {'model': 'Harley', 'price' : 450000}
]

print(sorted(Moter_bikes, key = lambda item: item['price'], reverse = True))