class HTMLNode:
    def __init__(
        self, tag: str | None = None, value: str | None = None,
        children: list | None = None, props: dict | None = None
    ) -> None:
            self.tag = tag
            self.value = value
            self.children = children
            self.props = props

    def to_html(self) -> None:
        raise NotImplementedError

    def props_to_html(self) -> str:
        result = ""
        if self.props is None:
            return result

        for item in self.props:
            result = result + " " + f'{item}="{self.props[item]}"'

        return result

    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: dict | None = None) -> None:
         super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if self.value is None:
                raise ValueError("Error: All leaf nodes must have a value")
        if self.tag is None:
                return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, {self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list, props: dict | None = None) -> None:
         super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("Error: tag is missing")
        if self.children is None:
            raise ValueError("Error: missing children")

        children_html = "".join(child.to_html() for child in self.children)
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"
