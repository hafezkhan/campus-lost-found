class LostItem:
    """A lost item with an ID, name, category, location and status."""

    __slots__ = ['__ID', '__name', '__category', '__location', '__status']  # only these private fields allowed

    def __init__(self, ID, name, category, location):
        """Validate the values and create the item with status 'Lost'."""
        if type(ID) != int or ID <= 0:  # ID must be a positive whole number
            raise ValueError('ID must be a positive integer')

        if type(name) != str or type(category) != str or type(location) != str:  # text fields must be strings
            raise ValueError('Name, category and location must be text')

        if name.strip() == "":  # empty or spaces only
            raise ValueError('Name cannot be empty')

        if category.strip() == "":
            raise ValueError('Category cannot be empty')

        if location.strip() == "":
            raise ValueError('Location cannot be empty')

        self.__ID = ID  # private fields (two underscores)
        self.__name = name
        self.__category = category
        self.__location = location
        self.__status = 'Lost'  # every new item starts as Lost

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
        """Return the item as 'ID | name | category | location | status'."""
        return f"{self.__ID} | {self.__name} | {self.__category} | {self.__location} | {self.__status}"

    def __eq__(self, other):
        """Two items are equal if they have the same ID."""
        if type(other) != LostItem:  # anything else is never equal (and cannot crash)
            return False
        return self.__ID == other.__ID  # compare IDs only

    def mark_claimed(self):
        """Change Lost to Claimed and return True; return False if already Claimed."""
        if self.__status == 'Lost':
            self.__status = 'Claimed'
            return True  # status changed
        return False  # already claimed, nothing changed
