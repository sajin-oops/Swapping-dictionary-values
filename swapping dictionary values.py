my_dictionary = {'a':1,'b':2,'c':3,'d':4}
print(f"Before swapping: {my_dictionary}")
swap_dict = {values:key for key, values in my_dictionary.items()}
print(f"Swapped values: {swap_dict}")

'''
O/P

Before swapping: {'a': 1, 'b': 2, 'c': 3, 'd': 4}
Swapped values: {1: 'a', 2: 'b', 3: 'c', 4: 'd'}

'''