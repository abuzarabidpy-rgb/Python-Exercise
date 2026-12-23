# any_and_all_function:

numbers1 = [2,4,6,8,10]
numbers2 = [1,3,5,7,9]

# No: 01
even1 = []
for num in numbers1:
    if num %2==0:
        even1.append(True)
print(even1)

# No: 02
# even1 = []
for num in numbers1:
    even1.append(num %2==0)
print(even1)

# No: 03
even1 = [num %2==0 for num in numbers1]
print(even1)

# all_function:
print(all([True, True, True, True, True]))

# No: 04
print(all([num %2==0 for num in numbers1]))

# any_function:
print(any([num %2==0 for num in numbers1]))

