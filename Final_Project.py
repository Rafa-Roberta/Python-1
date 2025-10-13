#Rafaela Silva 
#Final Project - Phyton 1


'''You are tasked with creating a simple inventory management system for a market. 
The system should allow users to add, update, view, and remove items from the inventory. 
Each item in the inventory will have a name, price, quantity, and category.
Functionality:
Add Item: Create a function add_item that allows users to add a new item to the inventory.
Users should input the name, price, quantity, and category of the item.
Update Item: Implement a function update_item that allows users to update the details of an existing item in the inventory. 
Users should be able to update the price, quantity, and category of the item.
View Inventory: Develop a function view_inventory that displays all items in the inventory along with their details
(name, price, quantity, and category).
Remove Item: Create a function remove_item that allows users to remove an item from the inventory based on its name.
Search by Category: Implement a function search_by_category that allows users to search for items in the inventory based 
on their category. The function should display all items belonging to the specified category.
Project Structure:
Define a list inventory to store the items in the market inventory. Each item should be represented as a dictionary with keys
for name, price, quantity, and category.
Implement the functions add_item, update_item, view_inventory, remove_item, and search_by_category to manage the inventory.
Create a main loop to interact with the user. The loop should prompt the user to choose from various options such as adding, 
updating, viewing, removing items, or searching by category.'''

inventory = []

def main():
  
    print("========= WELCOME TO THE INVENTORY MENU =========")
    while True:
        print("\n==== MENU ===\n")
        print("1. Add Item: ")
        print("2. Update Item: ")
        print("3. View Inventory: ")
        print("4. Remove Item: ")
        print("5. Search by Category: ")
        print("6. Exit\n")

        choice = input("Please, choose an option (1-6): ").strip()

        if choice == '1':
            add_item()
        elif choice == '2':
            update_item()
        elif choice == '3':
            view_inventory()
        elif choice == '4':
            remove_item()
        elif choice == '5':
            search_by_category()
        elif choice == '6':
            print("Exiting the inventory management system. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

def add_item():
    try:
      name = input("Enter the item name: ").strip()
      price = float(input("Enter the item price: ").strip())
      quantity = int(input("Enter the item quantity: ").strip())
      category = input("Enter the item category: ").strip()
       
      for item in inventory:
        if item["name"].lower() == name.lower():
          print("Item already exists in the inventory.Please use the update option.")
          return
        
        
        
      item = {
        "name": name,
        "price" : price,
        "quantity": quantity,
        "category": category,
      
                  
      }
      inventory.append(item)
      
      print(f"YAY, Item '{name}' added to the inventory.")
    except ValueError:
      print("Invalid input. Please enter the correct data types for price and quantity.")
      
def update_item():
  
  name = input("Please, enter the name of the item to update: ").strip()
  for item in inventory:
    
    if item["name"].lower() == name.lower():
      
      try:
        
        new_price = float(input("Enter the new price: ").strip())
        new_quantity = int(input("Enter the new quantity: ").strip())
        new_category = input("Enter the new category: ").strip()
        
        item["price"] = new_price
        item["quantity"] = new_quantity
        item["category"] = new_category
        
        print(f"YAY! Item '{name}' updated successfully.")
        return
      
      except ValueError:
        
        print("Invalid input. Please enter the correct data types for price and quantity.")
        return
      
  print(f"Item '{name}' not found in the inventory.")
  
def view_inventory():
  
  if not inventory:
    print("The inventory is empty.")
    return
  
  print("=== CURRENT INVENTORY === ")
  
  for item in inventory:
    print(f"Name: {item['name']}, Price: {item['price']}, Quantity: {item['quantity']}, Category: {item['category']}")
    
def remove_item():
  
  name = input("Enter the name of the item to remove: ").strip()
  
  for item in inventory:
    if item["name"].lower() == name.lower():
      inventory.remove(item)
      print(f"Item '{name}' removed from the inventory.")
      return
  print(f"Item '{name}' not found in the inventory.")
  
def search_by_category():
  category = input("Enter the category to search for: ").strip()
  found_items = [item for item in inventory if item["category"].lower() == category.lower()]
  
  if not found_items:
    print(f"No items found in the category '{category}'.")
    return
  
  print(f"Items in the category '{category}':")
  
  for item in found_items:
    print(f"Name: {item['name']}, Price: {item['price']}, Quantity: {item['quantity']}, Category: {item['category']}")
    

if __name__ == "__main__":
    main()