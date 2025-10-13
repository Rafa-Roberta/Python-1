#Rafaela Silva
#Assignment 18

'''Challenge: Ensure that the function works correctly with tuples of different lengths.
Description: Create a function called concat_tuples that takes two tuples as input and 
returns a new tuple containing all elements from both input tuples.'''

tuples = str(input("Enter the first tuple elements: "))
tuple_one = tuple(tuples.split(","))
tuples = str(input("Enter the second tuple elements: "))
tuple_two = tuple(tuples.split(","))

def concat_tuples(tuple_one, tuple_two):
    return tuple_one + tuple_two

print(concat_tuples(tuple_one, tuple_two))