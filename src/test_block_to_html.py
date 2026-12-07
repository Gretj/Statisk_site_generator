import unittest
from block_to_HTML import markdown_to_html_node

class TestBlockToHTML(unittest.TestCase):
    def test_paragraphs(self):
        md = """
    This is **bolded** paragraph
    text in a p
    tag here

    This is another paragraph with _italic_ text and `code` here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
    ```
    This is text that _should_ remain
    the **same** even with inline stuff
    ```
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_header(self):
        md = """
    ### This is **bolded** paragraph

    - Unorder list here
    - and here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
             html,
             "<div><h3>This is <b>bolded</b> paragraph</h3><ul><li>Unorder list here</li><li>and here</li></ul></div>",
        )

    def test_order_list(self):
        md = """
    This is **bolded** paragraph

    1. Ordered list here
    2. and here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
             html,
             "<div><p>This is <b>bolded</b> paragraph</p><ol><li>Ordered list here</li><li>and here</li></ol></div>",
        )
