# Practice:
# simple_method:
def average_finder(l1,l2):
    average = []
    for pair in zip(l1,l2):
        average.append(sum(pair)/len(pair))
    return average

print(average_finder([1,2,3], [4,5,6]))

# lambda_function:
average_finder = lambda l1,l2: [sum(pair)/len(pair) for pair in zip(l1,l2)]
print(average_finder([1,2,3], [4,5,6]))

# simple_method:
def average_finder(*args):
    average = []
    for pair in zip(*args):
        average.append(sum(pair)/len(pair))
    return average
print(average_finder([1,2,3], [4,5,6], [7,8,9]))

# lambda_function:
average_finder = lambda *args: [sum(pair)/len(pair) for pair in zip(*args)]
print(average_finder([1,2,3], [4,5,6], [7,8,9]))