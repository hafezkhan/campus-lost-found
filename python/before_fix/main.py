from lost_item import LostItem
from lost_found_system import LostFoundSystem

def main():
    lost = LostFoundSystem()
    while True:
        print("\n1 Register Lost Item")
        print("2 Search for Item")
        print("3 Claim an Item")
        print("4 Display All Items")
        print("5 Save Records")
        print("6 Load Records")
        print("7 Exit")
        choice = input('Enter your choice: ')

        if choice == '1':
            try:
                item_id = int(input('Enter item ID: '))
                name = input('Enter item name: ')
                category = input('Enter item category: ')
                location = input('Enter item location: ')
                item = LostItem(item_id,name, category, location)
            except ValueError as e:
                print(f'Error: {e}')
                continue
            if lost.add_item(item):
                print("Item registered successfully!")
            else:
                print(f"Error: Item ID {item_id} already exists!")

        elif choice == '2':
            try:
                item_id = int(input('Enter item ID to search: '))
            except ValueError:
                print('Error: ID must be a number')
                continue
            found = lost.search_item(item_id)
            if found is None:
                print(f'Item {item_id} not found.')
            else:
                print('Item Found!')
                print(found)

        elif choice == '3':
            try:
                item_id = int(input('Enter item ID to claim: '))
            except ValueError:
                print('Error: ID must be a number')
                continue
            if lost.search_item(item_id) is None:
                print(f'Item {item_id} not found.')
            elif lost.claim_item(item_id):
                print(f'Item {item_id} successfully marked as Claimed!')
            else:
                print('Item is already claimed. No changes made.')

        elif choice == '4':
            lost.display_items()

        elif choice == '5':
            filename = input('Enter filename to save (e.g. items.txt): ')
            lost.save_items(filename)

        elif choice == '6':
            filename = input('Enter filename to load (e.g. items.txt): ')
            lost.load_items(filename)

        elif choice == '7':
            print("Thank you for using Campus Lost & Found! ")
            break
        else:
            print('Invalid choice, Please enter 1-7')

if __name__ == '__main__':
    main()
