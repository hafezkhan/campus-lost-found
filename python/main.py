from lost_item import LostItem
from lost_found_system import LostFoundSystem


def main():
    """Run the Campus Lost & Found menu until the user chooses Exit."""
    lost = LostFoundSystem()  # one system holds all items

    while True:  # repeat the menu until Exit
        print("\n1 Register Lost Item")
        print("2 Search for Item")
        print("3 Claim an Item")
        print("4 Display All Items")
        print("5 Save Records")
        print("6 Load Records")
        print("7 Exit")
        choice = input('Enter your choice: ')

        if choice == '1':  # Register
            try:
                item_id = int(input('Enter item ID: '))  # input() is text, so convert it
            except ValueError:
                print('Error: ID must be a number')
                continue  # back to the menu
            name = input('Enter item name: ')
            category = input('Enter item category: ')
            location = input('Enter item location: ')
            try:
                item = LostItem(item_id, name, category, location)  # LostItem validates the values
            except ValueError as e:
                print(f'Error: {e}')
                continue
            if lost.add_item(item):
                print("Item registered successfully!")
            else:  # ID already exists
                print(f"Error: Item ID {item_id} already exists!")

        elif choice == '2':  # Search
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

        elif choice == '3':  # Claim
            try:
                item_id = int(input('Enter item ID to claim: '))
            except ValueError:
                print('Error: ID must be a number')
                continue
            # Search first so "not found" and "already claimed" get different messages
            if lost.search_item(item_id) is None:
                print(f'Item {item_id} not found.')
            elif lost.claim_item(item_id):
                print(f'Item {item_id} successfully marked as Claimed!')
            else:
                print('Item is already claimed. No changes made.')

        elif choice == '4':  # Display
            lost.display_items()

        elif choice == '5':  # Save (the method prints its own message)
            filename = input('Enter filename to save: ')
            lost.save_items(filename)

        elif choice == '6':  # Load (the method prints its own message)
            filename = input('Enter filename to load: ')
            lost.load_items(filename)

        elif choice == '7':  # Exit
            print("Thank you for using Campus Lost & Found! Goodbye!")
            break

        else:
            print('Invalid choice, Please enter 1-7')


if __name__ == '__main__':  # run only when this file is executed directly
    main()
