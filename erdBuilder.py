from graphviz import Digraph

from erb_collections.entity import Entity
from erb_collections.relationship import Relationship


class ERDBuilder:
    """
    A Entity-Relationship Diagram Builder using GraphViz.

    This class takes a list of entities and relationships and generates
    a visual representation of their connections in various formats (PDF, PNG, SVG).

    Args:
        entities (list[Entity]): List of entities to be included in the diagram
        relationships (list[Relationship]): List of relationships between entities
    """

    def __init__(self, entities: list[Entity], relationships: list[Relationship]):

        self.entities = entities

        self.relationships = relationships

        self.diGraph = Digraph()

        self.entity_color = 'white'  # Red for entities
        self.relationship_color = 'white'  # Light pink for relationships
        self.attribute_color = 'white'

    def _add_entity(self, entity: Entity):
        """
        Add an entity and its attributes to the diagram.

        Args:
            entity (Entity): The entity to be added to the diagram
        """
        with self.diGraph.subgraph(name=entity.name) as diGraph:
            diGraph.node(entity.name, shape='rectangle', style='filled', fillcolor=self.entity_color, label=entity.name)
            for attrib in entity.attribs:
                diGraph.node(attrib.name, attrib.name, shape='oval')
                diGraph.edge(entity.name, attrib.name, dir='forward')

    def _add_relationship(self, rel: Relationship):
        """
        Add a relationship between entities to the diagram.

        Args:
            rel (Relationship): The relationship to be added to the diagram
        """
        self.diGraph.node(rel.rel_name, shape='diamond', style='filled', fillcolor=self.relationship_color,
                          label=rel.rel_name)
        self.diGraph.edge(rel.parent_entity.name, rel.rel_name, dir='forward',
                          label=rel.cardinality.value.split(":")[0])
        self.diGraph.edge(rel.rel_name, rel.child_entity.name, dir='forward', label=rel.cardinality.value.split(":")[1])

    def add_attribute(self, name, is_primary=False):
        """
        Add an attribute to the diagram.

        Args:
            name (str): Name of the attribute
            is_primary (bool): Whether the attribute is a primary key (default: False)
        """
        if is_primary:
            label = f'<<u>{name}</u>>'
            self.diGraph.node(name, shape='ellipse', style='filled', fillcolor=self.attribute_color, label=label)
        else:
            self.diGraph.node(name, shape='ellipse', style='filled', fillcolor=self.attribute_color, label=name)

    def build(self):
        """
        Build the ERD by adding all entities and relationships to the diagram.
        """
        for entity in self.entities:
            self._add_entity(entity)
        self.diGraph.attr(rank='same')
        for relationship in self.relationships:
            self._add_relationship(relationship)

    def savePDf(self, file_name: str):
        """
        Save the diagram as a PDF file.

        Args:
            file_name (str): Name of the output file (without extension)
        """
        self._save(filename=file_name, format='pdf')

    def savePNG(self, file_name: str):
        """
        Save the diagram as a PNG file.

        Args:
            file_name (str): Name of the output file (without extension)
        """
        self._save(filename=file_name, format='png')

    def saveSVG(self, file_name: str):
        """
        Save the diagram as an SVG file.

        Args:
            file_name (str): Name of the output file (without extension)
        """
        self._save(filename=file_name, format='svg')

    def _save(self, filename: str, format: str):
        """
        Internal method to save the diagram in the specified format.

        Args:
            filename (str): Name of the output file (without extension)
            format (str): Format to save the diagram (pdf, png, or svg)
        """
        self.diGraph.render(filename=filename, format=format, cleanup=True)
