from lost_item import LostItem


class LostFoundSystem:
    """Manages a list of LostItem objects and saves/loads them to a file."""

    def __init__(self):
        self.__items = []  # private list of LostItem objects

    def add_item(self, item):
        """Add the item and return True; return False if its ID already exists."""
        for i in self.__items:
            if i.get_id() == item.get_id():  # duplicate ID found
                return False
        self.__items.append(item)  # only reached when no duplicate was found
        return True

    def search_item(self, item_id):
        """Return the item with this ID, or None if it is not found."""
        for i in self.__items:
            if i.get_id() == item_id:
                return i
        return None  # checked every item, no match

    def claim_item(self, item_id):
        """Claim the item; return True only if its status changed."""
        found = self.search_item(item_id)
        if found is None:  # no item with this ID
            return False
        return found.mark_claimed()  # True if Lost became Claimed

    def display_items(self):
        """Print every item using its __str__ format."""
        for i in self.__items:
            print(i)  # print() uses __str__

    def save_items(self, filename):
        """Save items as comma-separated lines and return how many were saved."""
        count = 0
        with open(filename, 'w') as file:  # 'w' creates or overwrites the file
            for i in self.__items:
                # A comma inside a field would break the file format
                if ',' in i.get_name() or ',' in i.get_category() or ',' in i.get_location():
                    continue
                file.write(f"{i.get_id()},{i.get_name()},{i.get_category()},{i.get_location()},{i.get_status()}\n")  # one item per line
                count += 1
        print(f"{count} records saved successfully!")
        return count

    def load_items(self, filename):
        """Replace the items with the valid records in the file; return how many loaded."""
        new_items = []  # a missing file must not wipe the current records
        count = 0
        try:
            with open(filename, 'r') as file:
                for line in file:  # one record per line
                    parts = line.strip().split(',')  # remove the newline, split into fields
                    if len(parts) != 5:  # missing or extra fields
                        continue

                    try:
                        item_id = int(parts[0])
                    except ValueError:  # ID is not a number
                        continue
                    if item_id <= 0:  # ID is not positive
                        continue

                    if parts[4] != 'Lost' and parts[4] != 'Claimed':  # invalid status
                        continue

                    duplicate = False
                    for i in new_items:  # ID already loaded from this file?
                        if i.get_id() == item_id:
                            duplicate = True
                    if duplicate:
                        continue

                    try:
                        item = LostItem(item_id, parts[1], parts[2], parts[3])
                    except ValueError:  # e.g. empty name
                        continue

                    if parts[4] == 'Claimed':  # new items start as Lost, so restore Claimed
                        item.mark_claimed()
                    new_items.append(item)
                    count += 1
        except FileNotFoundError:
            print("Error: File not found! 0 records loaded.")
            return 0  # current records are kept

        self.__items = new_items  # replace, so loading twice never duplicates
        print(f"{count} records loaded successfully!")
        return count
