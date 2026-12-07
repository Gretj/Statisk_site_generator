import re
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered list"
    ORDERED_LIST = "ordered list"

def block_to_block_type(block: str) -> BlockType:
    parts = block.split("\n")
    if re.match(r"#{1,6} ", block):
        return BlockType.HEADING

    elif block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE

    elif block.startswith(">"):
        check = True
        for line in parts:
            if line.startswith(">") != True:
                check = False
        if check is True:
            return BlockType.QUOTE

    elif block.startswith("- "):
        check = True
        for line in parts:
            if line.startswith("- ") != True:
                check = False
        if check is True:
            return BlockType.UNORDERED_LIST

    elif block.startswith("1. "):
        i = 1
        check = True
        for line in parts:
            if line.startswith(f"{i}. ") != True:
                check = False
            i += 1
        if check is True:
            return BlockType.ORDERED_LIST


    return BlockType.PARAGRAPH
