import unittest

from htmlnode import *

class TestHTMLNode(unittest.TestCase):
    def test_repr(self):
        node1 = HTMLNode("a", 
                        "this is a node", 
                        props = {"href": "https://www.google.com",
                                 "target": "_blank"})
        node2 = HTMLNode()
        node3 = HTMLNode("h1", 
                        "this is another node", 
                        [node1])
        
        expected_out_node1 = "HTMLNode(tag = a, value = this is a node, children = None, props = {'href': 'https://www.google.com', 'target': '_blank'})"
        expected_out_node2 = "HTMLNode(tag = None, value = None, children = None, props = None)"
        expected_out_node3 = "HTMLNode(tag = h1, value = this is another node, children = [HTMLNode(tag = a, value = this is a node, children = None, props = {'href': 'https://www.google.com', 'target': '_blank'})], props = None)"
        
        self.assertEqual(node1.__repr__(), expected_out_node1)
        self.assertEqual(node2.__repr__(), expected_out_node2)
        self.assertEqual(node3.__repr__(), expected_out_node3)
        
    def test_to_html_props(self):
        node1 = HTMLNode("a", 
                        "this is a node", 
                        props = {"href": "https://www.google.com",
                                 "target": "_blank"})
        node2 = HTMLNode()
        node3 = HTMLNode("h1", 
                        "this is another node", 
                        [node1])
        
        expected_out_node1 = ' href="https://www.google.com" target="_blank"'
        expected_out_node2 = ""
        expected_out_node3 = ""
        
        self.assertEqual(node1.props_to_html(), expected_out_node1)
        self.assertEqual(node2.props_to_html(), expected_out_node2)
        self.assertEqual(node3.props_to_html(), expected_out_node3)
        
    def test_values(self):
        node1 = HTMLNode("a", 
                        "this is a node", 
                        props = {"href": "https://www.google.com",
                                 "target": "_blank"})
        
        expected_out_tag = "a"
        expected_out_value = "this is a node"
        expected_out_children = None
        expected_out_props = {"href": "https://www.google.com", "target": "_blank"}
        
        self.assertEqual(node1.tag, expected_out_tag)
        self.assertEqual(node1.value, expected_out_value)
        self.assertEqual(node1.children, expected_out_children)
        self.assertEqual(node1.props, expected_out_props)
        
if __name__ == "__main__":
    unittest.main()