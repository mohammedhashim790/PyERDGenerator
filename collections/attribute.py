

class Attribute:
    """
    Represents an attribute in an Entity-Relationship Diagram (ERD).
    This class is used to define properties/columns of entities in the ERD,
    with support for marking attributes as primary keys.
    """

    def __init__(self, name: str, is_primary: bool = False):
        """
        Initialize an Attribute instance.

        Args:
            name (str): The name of the attribute
            is_primary (bool, optional): Indicates if this is a primary key attribute. 
                                      Defaults to False.
        """
        self.name = name
        self.is_primary = is_primary
