# Advance_min_and_max_function:

names = ['Muhammad Abuzar', 'Muhammad Irfan', 'Muhammad Anas']
print(max(names, key = lambda item: len(item)))
print(min(names, key = lambda item: len(item)))

city = ['Karachi', 'Lahore', 'Bahawalpur']
print(max(city, key = lambda item: len(item)))
print(min(city, key = lambda item: len(item)))

students = {
    'Abuzar' : {'score': 90, 'age': 17},
    'Irfan' : {'score': 85, 'age': 16},
    'Anas' : {'score': 80, 'age': 18}
}

print(max(students, key = lambda item: students[item]['score']))
print(min(students, key = lambda item: students[item]['score']))

students2 =[
    {'name': 'Abuzar', 'score': 90, 'age': 17},
    {'name': 'Irfan', 'score': 80, 'age': 16},
    {'name': 'Anas', 'score': 70, 'age': 15}
]

print(max(students2, key = lambda item: item.get('age')))
print(min(students2, key = lambda item: item.get('age')))