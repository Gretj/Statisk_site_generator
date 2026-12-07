import unittest
from textnode import TextNode, TextType, text_node_to_html_node
from main import extract_title


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_url(self):
        node = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
        node2 = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
        self.assertEqual(node, node2)

    def test_not_eq_link(self):
        node = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_not_eq_image(self):
        node = TextNode("This is some text", TextType.IMAGE, "https://share.google/TuiX1o4O5XD7dly99")
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_text_italic(self):
        node = TextNode("Hobits love to eat", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "Hobits love to eat")

    def test_text_image(self):
        node = TextNode("This some random text", TextType.IMAGE, "https://docs.python.org/3/howto/enum.html")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "https://docs.python.org/3/howto/enum.html", "alt": "This some random text"})

    def test_text_error(self):
        node = TextNode("Hobits love to eat", TextType.ITALIC)
        node.text_type = "sodfgsfg"
        with self.assertRaisesRegex(Exception, "Error: text type is not in TextNode"):
            text_node_to_html_node(node)

    def test_extract_title(self):
        text = "# Some title here"
        extract = extract_title(text)
        self.assertEqual(extract, "Some title here")

    def test_extract_title_empty_line(self):
        text = """
    # Some title here
    """
        extract = extract_title(text)
        self.assertEqual(extract, "Some title here")



if __name__ == "__main__":
    unittest.main()
