def markdown_to_blocks(markdown:str) -> list[str]:
    split_text = markdown.split('\n\n')
    blocks = []
    for line in split_text:
        if line.strip() == "":
            continue

        strip_line = line.strip()
        new_line = strip_line.split("    ")
        blocks.append("".join(new_line))

    return blocks
