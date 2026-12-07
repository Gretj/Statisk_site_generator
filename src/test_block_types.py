import unittest
from block_types import block_to_block_type, BlockType

class TestBlocksType(unittest.TestCase):
    def test_block_types_head(self):
        text = "### Some headliner for test"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.HEADING, type)

    def test_block_types_head_1(self):
        text = "# Some headliner for test"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.HEADING, type)

    def test_block_types_head_6(self):
        text = "###### Some headliner for test"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.HEADING, type)

    def test_block_types_wrong_head(self):
        text = "####### Some headliner for test"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)

    def test_block_types_head_without_space(self):
        text = "#####Some headliner for test"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)

    def test_block_types_code(self):
        text = """```
        Some randome text for test
        ```"""
        type = block_to_block_type(text)
        self.assertEqual(BlockType.CODE, type)

    def test_block_types_code_without_backticks_start(self):
        text = """``
        Some randome text for test
        ```"""
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)

    def test_block_types_code_without_backticks(self):
        text = """``
        Some randome text for test
        ``"""
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)

    def test_block_types_code_without_newline(self):
        text = "```Some randome text for test```"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)

    def test_block_types_quote(self):
        text = "> Some text\n>Random text"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.QUOTE, type)

    def test_block_types_quote_wrong(self):
        text = "> Some text\n>Random text\nWrong type"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)

    def test_block_types_unorder_list(self):
        text = "- Some text\n- Random text"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.UNORDERED_LIST, type)

    def test_block_types_unorder_list_without_space(self):
        text = "- Some text\n-Random text"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)

    def test_block_types_unorder_list_wrong_type(self):
        text = "- Some text\n- Random text\n> Some paragraph here"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)

    def test_block_types_ordered_list(self):
        text = "1. Some text\n2. Random text\n3. Live is good"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.ORDERED_LIST, type)

    def test_block_types_ordered_list_wrong_count_start(self):
        text = "0. Some text\n2. Random text\n3. Live is good"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)

    def test_block_types_ordered_list_wrong_count(self):
        text = "0. Some text\n5. Random text\n3. Live is good"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)

    def test_block_types_ordered_list_without_space(self):
        text = "1. Some text\n2.Random text\n3. Live is good"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)

    def test_block_types_ordered_list_wrong_type(self):
        text = "1. Some text\n- Random text\n3. Live is good"
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)

    def test_block_types_paragrapf(self):
        text = "Some plane text here."
        type = block_to_block_type(text)
        self.assertEqual(BlockType.PARAGRAPH, type)
