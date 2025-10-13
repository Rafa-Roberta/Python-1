#Rafaela Silva 
#Assignment 19

''' Implement the sorting algorithm without using any built-in sorting functions.
Description: Develop a function called sort_list that takes a list of numbers as input
and returns a new list containing the same elements sorted in ascending order.'''

list = str(input("Enter the list of numbers separeted by space: "))
list_one = list.split()

list_one = [int(i) for i in list_one]

def sort_list(list_one):
    for i in range(len(list_one)):
        for j in range(i + 1, len(list_one)):
            if list_one[i] > list_one[j]:
                list_one[i], list_one[j] = list_one[j], list_one[i]
    return list_one

print(sort_list(list_one))
    
    