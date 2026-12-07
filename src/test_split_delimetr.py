import unittest
from textnode import TextNode, TextType
from split_delimiter import split_nodes_delimiter, extract_markdown_images, extract_markdown_links
from split_delimiter import split_nodes_image, split_nodes_link, text_to_textnodes

class TestTextNode(unittest.TestCase):
    def test_one_node(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(new_nodes, [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
        ])
    def test_in_start(self):
        node = TextNode("**Bold text** in the start", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(new_nodes, [
            TextNode("Bold text", TextType.BOLD),
            TextNode(" in the start", TextType.TEXT),
        ])
    def test_multiple_nodes(self):
        nodes =[
            TextNode("This is text with a **bolded phrase** in the middle", TextType.TEXT),
            TextNode("This is a text node", TextType.BOLD),
            TextNode("This is text with a _italic phrase_ in the middle", TextType.TEXT),
        ]
        new_nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
        new_nodes = split_nodes_delimiter(new_nodes, "**", TextType.BOLD)
        self.assertEqual(new_nodes, [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("bolded phrase", TextType.BOLD),
            TextNode(" in the middle", TextType.TEXT),
            TextNode("This is a text node", TextType.BOLD),
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("italic phrase", TextType.ITALIC),
            TextNode(" in the middle", TextType.TEXT),
        ] )

    def test_palne_unclosed_bold(self):
        node = TextNode("Here we have the **beautiful text", TextType.TEXT)
        with self.assertRaises(ValueError) as cm:
            split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(str(cm.exception), f"invalid markdown: unclosed '**' in '{node.text}'")

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")], matches)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_images_start(self):
         node = TextNode(
             "![monkey](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQrIMmJGtOE8N-S59uEIwa8BPtRB0sSHeH3-k7nqC3zPA&s=10) became a meme",
             TextType.TEXT,
         )
         new_nodes = split_nodes_image([node])
         self.assertListEqual(
             [
                 TextNode("monkey", TextType.IMAGE, "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQrIMmJGtOE8N-S59uEIwa8BPtRB0sSHeH3-k7nqC3zPA&s=10"),
                 TextNode(" became a meme", TextType.TEXT),
             ],
             new_nodes,
         )

    def test_split_just_image(self):
         node = TextNode(
             "![hatsune miku](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSn3FyfNLMnwBt2ODmuvtOHoiVYuEqrLaMVzVrihjXSWw&s=10)",
             TextType.TEXT,
         )
         new_nodes = split_nodes_image([node])
         self.assertListEqual(
             [
                 TextNode("hatsune miku", TextType.IMAGE, "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSn3FyfNLMnwBt2ODmuvtOHoiVYuEqrLaMVzVrihjXSWw&s=10"),
             ],
             new_nodes,
         )

    def test_split_image_just_text(self):
          node = TextNode(
              "Lovely day to become a hiro",
              TextType.TEXT,
          )
          new_nodes = split_nodes_image([node])
          self.assertListEqual(
              [
                  TextNode("Lovely day to become a hiro", TextType.TEXT),
              ],
              new_nodes,
          )

    def test_split_image_another_type(self):
          node = TextNode("Lovely day to become a hiro", TextType.BOLD)
          new_nodes = split_nodes_image([node])
          self.assertListEqual(
              [
                  TextNode("Lovely day to become a hiro", TextType.BOLD),
              ],
              new_nodes,
          )

    def test_split_link(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
            ],
            new_nodes,
        )

    def test_split_link_start(self):
            node = TextNode(
                "[to boot dev](https://www.boot.dev) this link in start",
                TextType.TEXT,
            )
            new_nodes = split_nodes_link([node])
            self.assertListEqual(
                [
                    TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                    TextNode(" this link in start", TextType.TEXT),
                ],
                new_nodes,
            )

    def test_split_just_link(self):
            node = TextNode(
                "[to boot dev](https://www.boot.dev)",
                TextType.TEXT,
            )
            new_nodes = split_nodes_link([node])
            self.assertListEqual(
                [
                    TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                ],
                new_nodes,
            )

    def test_split_link_just_text(self):
            node = TextNode(
                "I miss this link in start",
                TextType.TEXT,
            )
            new_nodes = split_nodes_link([node])
            self.assertListEqual(
                [
                    TextNode("I miss this link in start", TextType.TEXT),
                ],
                new_nodes,
            )

    def test_split_link_wrong_type(self):
            node = TextNode(
                "I miss this link in start",
                TextType.ITALIC,
            )
            new_nodes = split_nodes_link([node])
            self.assertListEqual(
                [
                    TextNode("I miss this link in start", TextType.ITALIC),
                ],
                new_nodes,
            )

    def test_split_link_without_text(self):
            node = TextNode(
                "",
                TextType.TEXT,
            )
            new_nodes = split_nodes_link([node])
            self.assertListEqual(
                [],
                new_nodes,
            )

    def test_split_link_multiple_nodes(self):
             nodes = [
                 TextNode("",TextType.TEXT,),
                 TextNode("I miss this link in start", TextType.ITALIC),
                 TextNode(
                     "This is text with a link [to boot dev](https://www.boot.dev)[to youtube](https://www.youtube.com/@bootdotdev)",
                     TextType.TEXT,
                 ),
                 TextNode(
                     "This is text with a link [stack overflow](https://stackoverflow.com/questions) and image ![image](https://i.imgur.com/zjjcJKZ.png)",
                     TextType.TEXT,
                 )
             ]
             new_nodes = split_nodes_link(nodes)
             self.assertListEqual(
                 [
                      TextNode("I miss this link in start", TextType.ITALIC),
                      TextNode("This is text with a link ", TextType.TEXT),
                      TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                      TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
                      TextNode("This is text with a link ", TextType.TEXT),
                      TextNode("stack overflow", TextType.LINK, "https://stackoverflow.com/questions"),
                      TextNode(" and image ![image](https://i.imgur.com/zjjcJKZ.png)", TextType.TEXT),
                 ],
                 new_nodes,
             )
    def test_text_to_textnode(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        nodes = text_to_textnodes(text)
        self.assertEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            nodes
        )
    def test_text_to_textnode_just_text(self):
            text = "This is some random text about nothing"
            nodes = text_to_textnodes(text)
            self.assertEqual(
                [
                    TextNode("This is some random text about nothing", TextType.TEXT),
                ],
                nodes
            )

    def test_text_to_textnode_empty(self):
        text = ""
        nodes = text_to_textnodes(text)
        self.assertEqual(
            [],
            nodes
        )


if __name__ == "__main__":
    unittest.main()
