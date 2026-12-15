shopping_list = ["apples", "bread", "milk", "eggs"]
print(f"We have {len(shopping_list)} items on the list.")

# append adds one element
shopping_list.append(["flour", "sugar", "baking powder"])
print(shopping_list)

# extend adds individual elements
shopping_list = ["apples", "bread", "milk", "eggs"]
shopping_list.extend(["flour", "sugar", "baking powder"])
print(f"We have {len(shopping_list)} items on the list.")
print(shopping_list)

for item in shopping_list:
    print(item)
