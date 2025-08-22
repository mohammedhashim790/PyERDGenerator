from erb_collections.attribute import Attribute


class Entity:
    """
    Represents an entity in an Entity-Relationship Diagram (ERD).
    This class defines database tables/entities with their attributes and relationships.
    """

    def __init__(self, name: str, attributes: list[Attribute]):
        """
        Initialize an Entity instance.

        Args:
            name (str): The name of the entity
            attributes (list[Attribute]): List of attributes belonging to this entity
        """
        self.name = name

        self.attribs = attributes

        self.rels = []

    def addAttribute(self, attrib: Attribute):
        """
        Add a single attribute to this entity.

        Args:
            attrib (Attribute): The attribute to add
        """
        self.attribs.append(attrib)

    def addAttributes(self, attribs: list[Attribute]):
        """
        Add multiple attributes to this entity.

        Args:
            attribs (list[Attribute]): List of attributes to add
        """
        self.attribs.extend(attribs)
