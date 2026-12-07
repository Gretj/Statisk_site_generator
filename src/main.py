import os
import sys
import shutil
from textnode import TextNode, TextType
from block_to_HTML import markdown_to_html_node


def main():
    poster = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
    print(poster)
    path = sys.argv
    basepath = ""
    if len(path) < 2:
        basepath = "/"
    else:
        basepath = path[1]
    copy_files("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)

def copy_files(source_directory: str, destination_directory: str):
    source_directory_abs = os.path.abspath(source_directory)
    destination_directory_abs = os.path.abspath(destination_directory)

    if os.path.isfile(source_directory_abs):
        raise Exception("Error: source directory is a file")

    if os.path.isfile(destination_directory_abs):
        raise Exception("Error: destination directory is a file")

    if os.path.exists(source_directory_abs) is False:
        raise Exception("Error: source directory is not exist")

    if os.path.exists(destination_directory_abs):
        shutil.rmtree(destination_directory_abs)

    os.mkdir(destination_directory_abs)

    if os.path.isdir(destination_directory_abs) is True:
        for item in os.listdir(source_directory_abs):
            item_dir = os.path.normpath(os.path.join(source_directory_abs, item))
            item_sourse = os.path.normpath(os.path.join(destination_directory_abs, item))
            if os.path.isdir(item_dir):
                copy_files(item_dir, item_sourse)
            else:
                shutil.copy(item_dir, destination_directory_abs)
                print(item_dir, item_sourse)


def extract_title(markdown:str) -> str:
    text = markdown.split("\n")

    for line in text:
        line = line.strip()
        if line.startswith("# "):
            title = line.removeprefix("# ")
            return title


    raise ValueError("Error: there is no h1 header")





def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}.")

    file_content_from = ""
    file_content_template = ""

    from_path_abs = os.path.abspath(from_path)
    template_path_abs = os.path.abspath(template_path)
    dest_path_abs = os.path.abspath(dest_path)

    if os.path.isfile(from_path_abs) is False:
        raise ValueError(f"Error: {from_path} is not a file")

    if os.path.isfile(template_path_abs) is False:
        raise ValueError(f"Error: {template_path} is not a file")

    with open(from_path_abs, "r") as f:
        file_content_from = f.read()

    with open(template_path_abs , "r") as f:
        file_content_template = f.read()

    content = markdown_to_html_node(file_content_from)
    content = content.to_html()
    title = extract_title(file_content_from)

    result = file_content_template.replace("{{ Title }}", title)
    result = result.replace("{{ Content }}", content)
    result = result.replace('href="/', f'href="{basepath}')
    result = result.replace('src="/', f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_path_abs), exist_ok=True)

    with open(dest_path_abs, "w") as f:
        f.write(result)


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    dir_path_content_abs = os.path.abspath(dir_path_content)
    dest_dir_path_abs = os.path.abspath(dest_dir_path)

    if os.path.isfile(template_path) is False:
        raise ValueError(f"Error: {template_path} is not a file")

    if os.path.isdir(dir_path_content_abs):
        for item in os.listdir(dir_path_content_abs):
            item_dir = os.path.normpath(os.path.join(dir_path_content_abs, item))
            item_sourse = os.path.normpath(os.path.join(dest_dir_path_abs, item))
            item_basepath = os.path.normpath(os.path.join(dest_dir_path_abs, item))
            if os.path.isfile(item_dir):
                item_sourse = item_sourse.replace(".md", ".html")
                generate_page(item_dir, template_path, item_sourse,  basepath)
            else:
                generate_pages_recursive(item_dir, template_path, item_sourse, basepath)


if __name__ == "__main__":
    main()
