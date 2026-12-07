import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_props_to_HTML_None(self):
        node = HTMLNode(None, "this some value")
        result = node.props_to_html()
        self.assertEqual("", result)

    def test_props_to_HTML_multiple(self):
        props = {"href": "https://www.google.com", "target": "_blank",}
        node = HTMLNode(None, "this some value", None, props)
        result = node.props_to_html()
        self.assertEqual(' href="https://www.google.com" target="_blank"', result)

    def test_props_to_HTML_empty(self):
        props ={}
        node = HTMLNode(None, "this some value", None, props)
        result = node.props_to_html()
        self.assertEqual("", result)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html__a_props(self):
        props = {"href": "https://www.google.com", "target": "_blank",}
        node = LeafNode("a", "Click me!", props)
        self.assertEqual(node.to_html(), '<a href="https://www.google.com" target="_blank">Click me!</a>')

    def test_leaf_to_html_val(self):
        node = LeafNode(None, "This is a paragraph of text.")
        self.assertEqual(node.to_html(), "This is a paragraph of text.")

    def test_leaf_to_html_error(self):
        node = LeafNode(None, None)
        with self.assertRaisesRegex(ValueError, "Error: All leaf nodes must have a value"):
            node.to_html()

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_wrong_type(self):
         child = [None, "some text", LeafNode("cat", "Hello word!")]
         parent_node = ParentNode("saw", child)
         with self.assertRaises(AttributeError):
             parent_node.to_html()

    def test_to_html_with_child_props(self):
        props = {"href": "https://www.google.com", "target": "_blank",}
        child_node = LeafNode("span", "Here some random text", props)
        parent_node = ParentNode("qw", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            '<qw><span href="https://www.google.com" target="_blank">Here some random text</span></qw>'
        )

    def test_to_html_with_empty_child(self):
        parent_node = ParentNode("q", [])
        self.assertEqual(parent_node.to_html(), "<q></q>")

    def test_to_html_with_none_child(self):
        node = ParentNode("s", None)
        with self.assertRaisesRegex(ValueError, "Error: missing children"):
            node.to_html()

    def test_to_html_with_none_tag(self):
        child_node = LeafNode("span", "Here some random text")
        node = ParentNode(None, [child_node])
        with self.assertRaisesRegex(ValueError, "Error: tag is missing"):
            node.to_html()

    def test_to_html_with_many_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>",
        )

    def test_to_html_with_parent_props(self):
        node = ParentNode(
            "div",
            [LeafNode("span", "child")],
            {"class": "greeting", "id": "main"}
        )
        self.assertEqual(
            node.to_html(),
            '<div class="greeting" id="main"><span>child</span></div>'
        )



if __name__ == "__main__":
    unittest.main()
