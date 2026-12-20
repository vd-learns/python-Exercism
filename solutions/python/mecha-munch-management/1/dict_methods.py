"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add):
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """

    for item in items_to_add:
        if item in current_cart.keys():
            current_cart[item]+=1
        else:
            current_cart[item]=1
    return current_cart


def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """
    notes_dict = {}
    for item in notes:
        notes_dict[item]=1
    return notes_dict


def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """

    for item in recipe_updates:
        if item[0] in ideas.keys():
            ideas[item[0]]=item[1]
        else:
            ideas[item[0]]=item[1]
    return ideas
        


def sort_entries(cart):
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """

    return dict(sorted(cart.items()))


def send_to_store(cart, aisle_mapping):
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.


    fulfillment_cart = {}

    for item in cart.keys():
        fulfillment_cart[item] = [
            cart[item],
            aisle_mapping[item][0],
            aisle_mapping[item][1]
        ]

    return dict(sorted(fulfillment_cart.items(), reverse=True))  
    """    
    combined_dict = {}
    for key in sorted(cart.keys(),reverse=True):
        aisle_mapping_value_list = aisle_mapping[key].copy()
        aisle_mapping_value_list.insert(0,cart[key])
        #aisle_mapping_value_list = [cart[key]] + aisle_mapping[key]
        combined_dict[key] = aisle_mapping_value_list
    return combined_dict         


def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """
    updated_store_inventory_dict = {}
    for key in store_inventory.keys():
        updated_store_inventory_list = store_inventory[key].copy()
        if key in fulfillment_cart.keys():           
            updated_store_inventory_value = store_inventory[key][0]-fulfillment_cart[key][0]
            if updated_store_inventory_value <= 0:
                updated_store_inventory_list[0] = 'Out of Stock'
            else:
                updated_store_inventory_list[0] = updated_store_inventory_value           

        updated_store_inventory_dict[key]=updated_store_inventory_list
    return updated_store_inventory_dict
            
        
        
