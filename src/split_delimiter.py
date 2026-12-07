import re
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        parts = node.text.split(delimiter)
        if len(parts) % 2 == 0:
            raise ValueError(f"invalid markdown: unclosed '{delimiter}' in '{node.text}'")

        split_nodes = []
        for i, part in enumerate(parts):
            if part == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(part, TextType.TEXT))
            else:
                split_nodes.append(TextNode(part, text_type))

        new_nodes.extend(split_nodes)

    return new_nodes


def extract_markdown_images(text:str)->list[tuple]:
   matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
   return matches

def extract_markdown_links(text:str)->list[tuple]:
   matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
   return matches

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text == "":
            continue

        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        matches = extract_markdown_images(node.text)

        if matches == []:
            new_nodes.append(node)
            continue

        text = node.text

        split_nodes = []

        for item in matches:
            image_alt, image_link = item

            sections = text.split(f"![{image_alt}]({image_link})", 1)
            if sections[0] != "":
                split_nodes.append(TextNode(sections[0], TextType.TEXT))
            split_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
            text = sections[1]

        if text != "":
             split_nodes.append(TextNode(text, TextType.TEXT))


        new_nodes.extend(split_nodes)

    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text == "":
            continue

        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue


        matches = extract_markdown_links(node.text)

        if matches == []:
            new_nodes.append(node)
            continue

        text = node.text

        split_nodes = []

        for item in matches:
            text_alt, link = item

            sections = text.split(f"[{text_alt}]({link})", 1)
            if sections[0] != "":
                split_nodes.append(TextNode(sections[0], TextType.TEXT))
            split_nodes.append(TextNode(text_alt, TextType.LINK, link))
            text = sections[1]

        if text != "":
             split_nodes.append(TextNode(text, TextType.TEXT))


        new_nodes.extend(split_nodes)

    return new_nodes

def text_to_textnodes(text: str) -> list[TextNode]:
    node = TextNode(text, TextType.TEXT)
    result = split_nodes_delimiter([node], "**", TextType.BOLD)
    result = split_nodes_delimiter(result, "_", TextType.ITALIC)
    result = split_nodes_delimiter(result, "`", TextType.CODE)
    result = split_nodes_image(result)
    result = split_nodes_link(result)
    return result
