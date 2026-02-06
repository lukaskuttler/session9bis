def bond_greet(name):
    """
    return the bond greet:
    :param name: the name to use
    :return: string
    """
    return f"the name is: {name}"

def create_bond_name(first_name, last_name):
    """
    Returns: last name, first name last name
    :param first_name:
    :param last_name:
    :return:
    """
    return f"{last_name}, {first_name} {last_name}"

last_name = "Marchese"
first_name = "Angelica"
print(bond_greet(create_bond_name(first_name, last_name)))
print(bond_greet(create_bond_name(first_name)))

