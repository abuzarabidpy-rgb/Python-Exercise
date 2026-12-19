# Filter_Function:
def is_even(a):
    return a%2==0

numbers = [3,4,5,6,7,8,9,13,12,16,17]
print(list(filter(is_even, numbers)))

# Lambda_Function:
filtered_numbers = list(filter(lambda a: a%2==0, numbers))
print(filtered_numbers)

# List_Comprehension:
even_numbers = [i for i in numbers if i%2==0]
print(even_numbers)