class Statistics:
    """Represents a statistics object.
            
    Attributes:
        hp (int): object HP
        mana (int): object mana
        defense (int): object defense
        strength (int): object strength
        dexterity (int): object dexterity
        intelligence (int): object intelligence
        vitality (int): object vitality
        wisdom (int): object wisdom
        charisma (int): object wisdom
    """
    def __init__(self):
        self.hp = 100
        self.mana = 100
        self.defense = 5
        self.strength = 5
        self.dexterity = 5
        self.intelligence = 5
        self.vitality = 5
        self.wisdom = 5
        self.charisma = 5

class Inventory:
    """Represents an inventory object.
        
    Attributes:
        items (dict): map of item: count of items
    """
    def __init__(self):
        self.items = {} # itemObj: count

    def check(self, itemName: str) -> bool:
        """Check if item is in inventory.

        Attributes:
            itemName (str): name of item
        """
        return True if itemName in self.items else False

    def add(self, itemName: str, count=0) -> None:
        """Add an item to the inventory.
        
        Args:
            itemName (str): name of item
            count (int, optional): count of item
        """
        if self.check(itemName):
            self.items[itemName] += 1
        else:
            self.items[itemName] = 1

    def remove(self, itemName: str) -> None:
        """Remove an item from the inventory.

        Args:
            itemName (str): name of item
        """
        if self.check(itemName):
            if self.items[itemName] > 1:
                self.items[itemName] -= 1
            else:
                del self.items[itemName]
        else:
            print("Item does not exist within inventory.")

class Character:
    """Represents a character object.
    
    Attributes:
        name (str): character name
        location (int): location of character (room number)
        inventory (Inventory): character inventory
        statistics (Statistics): character statistics
        curHP (int): current character HP
        curMana (int): current character mana
    """
    def __init__(self, name: str, location: int, inventory: Inventory | None = None, statistics: Statistics | None = None) -> None:
        self.name = name # character name
        self.location = location # room id
        self.curHP = 100
        self.curMana = 100
        self.inventory = Inventory()
        self.stats = Statistics()