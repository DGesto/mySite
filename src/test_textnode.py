import unittest

from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node1 = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        node3 = TextNode("This is a text node", TextType.BOLD, "www.google.com")
        node4 = TextNode("This is a text node", TextType.BOLD, "www.google.com")
        self.assertEqual(node1, node2)
        self.assertEqual(node3, node4)
        
    
    def test_not_equal(self):
        node1 = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD, "www.google.com")
        node3 = TextNode("This is another text node", TextType.BOLD)
        node4 = TextNode("This is a text node", TextType.TEXT)
        
        self.assertNotEqual(node1, node2)
        self.assertNotEqual(node1, node3)
        self.assertNotEqual(node1, node4)
        
if __name__ == "__main__":
    unittest.main()