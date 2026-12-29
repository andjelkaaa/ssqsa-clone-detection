import unittest

from ssqsa_clones.node import Node

class TestNode(unittest.TestCase):

    def test_node_creation(self):
        node = Node("FUNCTION_DECL", "add", 1, 0)

        self.assertEqual(node.type, "FUNCTION_DECL")
        self.assertEqual(node.text, "add")
        self.assertEqual(node.line, 1)
        self.assertEqual(node.column, 0)

    def test_node_can_have_children(self):
        child = Node("NAME", "add")
        parent = Node("FUNCTION_DECL", children=[child])

        self.assertEqual(len(parent.children), 1)
        self.assertEqual(parent.children[0].text, "add")

    def test_node_has_empty_children_by_default(self):
        node = Node("RETURN_STATEMENT")

        self.assertEqual(node.children, [])
    
    def test_nodes_have_separate_children_lists(self):
        first = Node("FUNCTION_DECL")
        second = Node("FUNCTION_DECL")

        first.children.append(Node("NAME", "add"))

        self.assertEqual(len(first.children), 1)
        self.assertEqual(len(second.children), 0)