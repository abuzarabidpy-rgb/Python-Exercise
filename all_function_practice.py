# Practice:

def My_sum(*args):
    if all([type(arg) == int or type(arg) == float for arg in args]):
        total = 0
        for num in args:
            total += num
        return total
    else:
        return 'wrong input'

print(My_sum(1, 2, 3, 4, 5.3))
print(My_sum(1, 2, 3, 4, 5.3, ['abuzar']))