class LostItem:
    __slots__ = ['__ID','__name','__category','__location','__status']
    def __init__(self,ID,name,category,location):

        if type(ID) != int or ID <= 0:
            raise ValueError('ID must be a positive integer')

        if name.strip() == "":
            raise ValueError('Name cannot be empty')

        if category.strip() == "":
            raise ValueError('Category cannot be empty')

        if location.strip() == "":
            raise ValueError('Location cannot be empty')

        self.__ID = ID
        self.__name = name
        self.__category = category
        self.__location = location
        self.__status = 'Lost'

    def get_id(self):
        return self.__ID

    def get_name(self):
        return self.__name

    def get_category(self):
        return self.__category

    def get_location(self):
        return self.__location

    def get_status(self):
        return self.__status

    def __str__(self):
        return f"{self.__ID} | {self.__name} | {self.__category} | {self.__location} | {self.__status}"

    def __eq__(self,other):
        if type(other) != LostItem:
            return False
        return self.__ID == other.__ID

    def mark_claimed(self):
        if self.__status == 'Lost':
            self.__status = 'Claimed'
            return True
        return False
