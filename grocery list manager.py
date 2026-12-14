# CREATE A GROCERY LIST MANAGER
# =====ADD ITEMS - VIEW ITEMS - REMOVE ITEMS - QUIT======

groceries = []

def add_items():
    item = input("add item: ")
    if item in groceries:
        print("item is already in list")
    else:
        groceries.append(item)
        print("item added")

def view_items():
    if len(groceries) == 0:
        print("list is empty")
    else:
        for i in range(len(groceries)):
            print(i + 1, "-", groceries[i])

def remove_items():
    if len(groceries) == 0:
        print("list is empty, nothing you can remove")
    else:
        delete = input("what do you want to remove: ")
        groceries.remove(delete)
        if delete.endswith("s"):
            print(f"{delete} are removed")
        else:
            print(f"{delete} is removed")

while True:
    print("====grocery list manager====")
    print("1. add item - 2. view items - 3. remove items - 4. quit")
    choice = input("choose: ")
    if choice == "1":
        add_items()
    elif choice == "2":
        view_items()
    elif choice == "3":
        remove_items()
    else:
        print("goodbye!!")
        break