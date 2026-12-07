import re
from split_blocks import markdown_to_blocks
from block_types import BlockType, block_to_block_type
from htmlnode import HTMLNode, ParentNode, LeafNode
from textnode import text_node_to_html_node, TextNode, TextType
from split_delimiter import text_to_textnodes

def markdown_to_html_node(markdown: str):
    blocks = markdown_to_blocks(markdown)
    children = []

    for block in blocks:
        block_type = block_to_block_type(block)
        node = block_type_to_parentnode(block, block_type)
        text = strip_text(block, block_type)
        if block_type == BlockType.CODE:
            node.children = [text_node_to_html_node(TextNode(text, TextType.CODE))]
        elif block_type == BlockType.ORDERED_LIST or block_type == BlockType.UNORDERED_LIST:
            node.children = text_to_children_list(text)
        else:
            node.children = text_to_children(text)

        children.append(node)

    return ParentNode("div", children)



def block_type_to_parentnode(text, block_type: BlockType)-> HTMLNode:
    match block_type:
        case BlockType.PARAGRAPH:
            return ParentNode("p", [])
        case BlockType.QUOTE:
            return ParentNode("blockquote", [])
        case BlockType.ORDERED_LIST:
            return ParentNode("ol", [])
        case BlockType.UNORDERED_LIST:
            return ParentNode("ul", [])
        case BlockType.CODE:
            return ParentNode("pre", [])
        case BlockType.HEADING:
            lengh = len(text) - len(text.lstrip("#"))
            return ParentNode(f"h{lengh}", [])

def strip_text(text:str, block_type: BlockType) -> str:
    split_text = text.split("\n")
    if block_type == BlockType.PARAGRAPH:
        return text
    if block_type == BlockType.CODE:
        text = text.removeprefix("```\n")
        text = text.removesuffix("```")
        return text

    if block_type == BlockType.HEADING:
        text = text.lstrip("#")
        text = text[1:]
        return text

    lines = []
    for line in split_text:
        if block_type == BlockType.QUOTE:
            line = line.removeprefix("> ")
            lines.append(line.removeprefix(">"))

        if block_type == BlockType.UNORDERED_LIST:
            lines.append(line.removeprefix("- "))

        if block_type == BlockType.ORDERED_LIST:
            lines.append(re.sub(r'^\d+\.\s*', '', line))

    return"\n".join(lines)



def text_to_children_list(text: str)-> list[LeafNode]:
    split_text = text.split("\n")
    result = []
    for line in split_text:
        children = []
        nodes = text_to_textnodes(line)
        for node in nodes:
            children.append(text_node_to_html_node(node))

        result.append(ParentNode("li", children))

    return result

def text_to_children(text: str)-> list[LeafNode]:
    text = text.replace("\n", " ")
    children = []
    nodes = text_to_textnodes(text)
    for node in nodes:
        children.append(text_node_to_html_node(node))

    return children
