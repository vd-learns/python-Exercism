"""Functions to keep track and alter inventory."""


def create_inventory(items):
    """Create a dict that tracks the amount (count) of each element on the `items` list.

    Parameters:
        items (list): Items to create an inventory from.

    Returns:
        dict: The inventory dictionary.
    """
    item_count = 0
    items_set = set(items)
    item_invetory = []
    for item in items_set:
        item_count = items.count(item)
        item_invetory_dict = (item,item_count)
        item_invetory.append(item_invetory_dict)
    return dict(item_invetory)
        


def add_items(inventory, items):
    """Add or increment items in inventory using elements from the items `list`.

    Parameters:
        inventory (dict): Dictionary of existing inventory.
        items (list): List of items to update the inventory with.

    Returns:
        dict: The inventory updated with the new items.
    """
    items_inventory = create_inventory(items)
    for key,value in items_inventory.items():
        if key in inventory.keys():
            inventory[key] += value
        else:
            inventory[key] = value
    return inventory



def decrement_items(inventory, items):
    """Decrement items in inventory using elements from the `items` list.

    Parameters:
        inventory (dict): Inventory dictionary.
        items (list): List of items to decrement from the inventory.

    Returns:
        dict: Updated inventory with items decremented.
    """

    items_inventory = create_inventory(items)
    for key,value in items_inventory.items():
        if key in inventory.keys():
            inventory[key] = max(inventory[key]-value,0)
    return inventory
    


def remove_item(inventory, item):
    """Remove item from inventory if it matches `item` string.

    Parameters:
        inventory (dict): Inventory dictionary.
        item (str): Item to remove from the inventory.

    Returns:
        dict: Updated inventory with item removed. Current inventory if item does not match.
    """

    if item in inventory.keys():
        inventory.pop(item)
    return inventory


def list_inventory(inventory):
    """Create a list containing only available (item_name, item_count > 0) pairs in inventory.

    Parameters:
        inventory (dict): An inventory dictionary.

    Returns:
        list[tuple]: List of key, value tuples from the inventory dictionary.
    """
    inventory_list = []
    for key,value in inventory.items():
        if value > 0:
            item_tuple = (key,value)
            inventory_list.append(item_tuple)
    return inventory_list
            
            
