shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "eggs", "cheese"]
print(f"We have {len(shopping_list)} items on the list.")
n = shopping_list.count("cheese")
print(f"There are {n} cheese items on the list.")

shopping_list.remove("cheese")
print(shopping_list)

for item in shopping_list.copy():
    if item == "cheese":
        shopping_list.remove(item)

print(shopping_list)
