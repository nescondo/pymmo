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
    def __init__(self, hp=100, mana=100, defense=5, strength=5, dexterity=5, intelligence=5, vitality=5, wisdom=5, charisma=5):
        self.hp = hp
        self.mana = mana
        self.defense = defense
        self.strength = strength
        self.dexterity = dexterity
        self.intelligence = intelligence
        self.vitality = vitality
        self.wisdom = wisdom
        self.charisma = charisma


class Vocation:
    """Represents a vocation object.
    
    Attributes:
        vocations (dict): dictionary of plain data statistics for each vocation.
    """

    def __init__(self):
        self.vocations = {
            "warrior": {
                "hp": 150,
                "mana": 50,
                "defense": 10,
                "strength": 10,
            },
            "mage": {
                "mana": 150,
                "intelligence": 10,
                "wisdom": 10,
            },
            "rogue": {
                "hp": 75,
                "dexterity": 10,
                "charisma": 10
            }
        }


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
    def __init__(self, name: str, location: int, vocation: Vocation, inventory: Inventory | None = None, statistics: Statistics | None = None):
        self.name = name
        self.location = location # room id
        self.vocation = vocation
        self.curHP = 100
        self.curMana = 100
        self.inventory = Inventory()
        self.stats = Statistics()


class Player:
    """Represents a player object.
        
    Attributes:
        character (Character): Character object
    """

    def __init__(self):
        self.accountId = 0 # placeholder
        self.password = "123" # placeholder
        self.character = Character()