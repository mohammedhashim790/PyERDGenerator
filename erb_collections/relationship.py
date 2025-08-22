from enum import Enum

from erb_collections.entity import Entity


class Cardinality(Enum):
    """
    Represents the possible cardinality types in Entity-Relationship Diagrams.
    """
    ONE_TO_ONE = "1:1"
    ONE_TO_MANY = "1:N"
    MANY_TO_MANY = "N:N"
    MANY_TO_ONE = "N:1"


class Relationship:
    """
    Represents a relationship between entities in an Entity-Relationship Diagram (ERD).
    This class defines the connections and cardinality between entities.
    """

    def __init__(self, parent_entity: Entity, child_entity: Entity, cardinality: Cardinality, rel_name: str):
        """
        Initialize a Relationship instance.
        
        Args:
            parent_entity (Entity): The parent/source entity in the relationship
            child_entity (Entity): The child/target entity in the relationship  
            cardinality (Cardinality): The cardinality type of the relationship
            rel_name (str): The name/label of the relationship
        """
        self.parent_entity = parent_entity

        self.child_entity = child_entity

        self.cardinality = cardinality

        self.rel_name = rel_name
