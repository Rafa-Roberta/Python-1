#Rafaela Silva 
#Assignment 17

'''Description: Develop a function called find_common_elements that takes two lists 
as input and returns a new list containing elements that are common to both input lists.
Optimize the function to handle large input lists efficiently.'''

list_one = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
list_two = ["A", "C", "E", "G", "I", "K", "L", "M", "N", "O"]

def find_common_elements(list1, list2):
    common_item = []
    
    for item in list1:
        
        if item in list2 and item not in common_item:
            common_item.append(item)
            
    return common_item

print(find_common_elements(list_one, list_two))