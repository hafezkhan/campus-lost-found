from lost_item import LostItem
class LostFoundSystem:
    def __init__(self):
        self.__items = []
    def add_item(self,item):
        for i in self.__items:
            if i.get_id() == item.get_id():
                return False
        self.__items.append(item)
        return True
    def search_item(self,item_id):
        for i in self.__items:
            if i.get_id() == item_id:
                return i
        return
    def claim_item(self,item_id):
        found = self.search_item(item_id)
        if found is None:
            return False
        return found.mark_claimed()
    def display_items(self):
        for i in self.__items:
            print(i)
    def save_items(self,filename):
        count = 0
        with open(filename,'w') as file:
            for i in self.__items:
                if ',' in i.get_name() or ',' in i.get_category() or ',' in i.get_location():
                    continue
                file.write(f"{i.get_id()},{i.get_name()},{i.get_category()},{i.get_location()},{i.get_status()}\n")
                count += 1
        print (f"{count} records saved successfully!")
        return count
    def load_items(self,filename):
        new_items = []
        count = 0
        try:
            with open(filename,'r') as file:
                for line in file:
                    parts = line.strip().split(',')
                    if len(parts) != 5:
                        continue
                    try:
                        item_id = int(parts[0])
                    except ValueError:
                        continue
                    if item_id <= 0:
                        continue
                    if parts[4] != 'Lost' and parts[4] != 'Claimed':
                        continue
                    duplicate = False
                    for i in new_items:
                        if i.get_id() == item_id:
                            duplicate = True
                    if duplicate:
                        continue
                    try:
                        item = LostItem(item_id, parts[1], parts[2], parts[3])
                    except ValueError:
                        continue
                    if parts[4] == 'Claimed':
                        item.mark_claimed()
                    new_items.append(item)
                    count += 1
        except FileNotFoundError:
            print("Error: File not found! 0 records loaded")
            return 0
        self.__items = new_items
        print(f"{count} records loaded successfully!")
        return count
