shopping_list = ["cheese", "apples", "bread", "cheese", "milk", "eggs", "cheese"]
apple_index = shopping_list.index("apples")
shopping_list[apple_index] = "bananas"

found = False
for item in shopping_list:
    if item == "soy milk":
        found = True
        break

if found:
    print("Soy milk is already on the list.")
else:
    print("There is no soy milk on the list.")

found = "milk" in shopping_list
if found:
    print("Milk is already on the list.")
else:
    print("There is no milk on the list.")

print(shopping_list)
