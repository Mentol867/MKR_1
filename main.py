from typing import List


class LightNode:
    """Базовий клас для елементів LightHTML."""

    def get_outer_html(self, depth: int = 0) -> str:
        raise NotImplementedError

    def get_inner_html(self, depth: int = 0) -> str:
        raise NotImplementedError

    def render(self) -> str:
        """Метод для візуального відображення елемента (наприклад, символами)."""
        raise NotImplementedError


class LightTextNode(LightNode):
    """Текстовий вузол, що містить лише текст."""

    def __init__(self, text: str):
        self.text = text

    def get_outer_html(self, depth: int = 0) -> str:
        return self.text

    def get_inner_html(self, depth: int = 0) -> str:
        return self.text

    def render(self) -> str:
        return self.text


class LightElementNode(LightNode):
    """Вузол-елемент, що може містити інші вузли."""

    def __init__(self, tag_name: str, display_type: str, closing_type: str, css_classes: List[str] = None):
        self.tag_name = tag_name
        self.display_type = display_type
        self.closing_type = closing_type  # 'single' або 'paired'
        self.css_classes = css_classes if css_classes is not None else []
        self.children: List[LightNode] = []

    def add(self, node: LightNode):
        self.children.append(node)

    def remove(self, node: LightNode):
        self.children.remove(node)

    @property
    def children_count(self) -> int:
        return len(self.children)

    def get_inner_html(self, depth: int = 0) -> str:
        if self.display_type == "block":
            return "\n".join(child.get_outer_html(depth) for child in self.children)
        else:
            return "".join(child.get_outer_html(depth) for child in self.children)

    def get_outer_html(self, depth: int = 0) -> str:
        indent = "  " * depth
        classes_str = f' class="{" ".join(self.css_classes)}"' if self.css_classes else ""

        if self.closing_type == 'single':
            return f"{indent}<{self.tag_name}{classes_str} />"

        if self.display_type == "block":
            inner = self.get_inner_html(depth + 1)
            if inner:
                return f"{indent}<{self.tag_name}{classes_str}>\n{inner}\n{indent}</{self.tag_name}>"
            else:
                return f"{indent}<{self.tag_name}{classes_str}></{self.tag_name}>"
        else:
            inner = self.get_inner_html(depth)
            return f"{indent}<{self.tag_name}{classes_str}>{inner}</{self.tag_name}>"

    def render(self) -> str:
        if self.tag_name == "table":
            rows_str = "\n".join(child.render() for child in self.children if child.render().strip())
            first_line_len = len(rows_str.split('\n')[0]) if rows_str else 0
            return rows_str + "\n" + "-" * first_line_len
        elif self.tag_name in ("thead", "tbody"):
            return "\n".join(child.render() for child in self.children if child.render().strip())
        elif self.tag_name == "tr":
            rendered_cells = [child.render() for child in self.children]
            padded_cells = [f"{cell:<10}" for cell in rendered_cells]
            row_str = "| " + " | ".join(padded_cells) + " |"
            return "-" * len(row_str) + "\n" + row_str
        elif self.tag_name in ("th", "td"):
            return "".join(child.render() for child in self.children)
        elif self.display_type == "block":
            return "\n".join(child.render() for child in self.children)
        else:
            return "".join(child.render() for child in self.children)


class H1Node(LightElementNode):
    def __init__(self):
        super().__init__("h1", "block", "paired")


class H2Node(LightElementNode):
    def __init__(self):
        super().__init__("h2", "block", "paired")


class BlockquoteNode(LightElementNode):
    def __init__(self):
        super().__init__("blockquote", "block", "paired")


class PNode(LightElementNode):
    def __init__(self):
        super().__init__("p", "block", "paired")


if __name__ == "__main__":
    table = LightElementNode("table", "block", "paired", ["table", "table-bordered"])

    # Створення заголовка таблиці
    thead = LightElementNode("thead", "block", "paired")
    tr_head = LightElementNode("tr", "block", "paired")

    headers = ["ID", "Name", "Age"]
    for header in headers:
        th = LightElementNode("th", "inline", "paired", ["header-cell"])
        th.add(LightTextNode(header))
        tr_head.add(th)

    thead.add(tr_head)
    table.add(thead)

    # Створення тіла таблиці
    tbody = LightElementNode("tbody", "block", "paired")

    data = [
        (1, "Alice", 25),
        (2, "Bob", 30),
        (3, "Charlie", 28)
    ]

    for row in data:
        tr = LightElementNode("tr", "block", "paired")
        for cell in row:
            td = LightElementNode("td", "inline", "paired", ["data-cell"])
            td.add(LightTextNode(str(cell)))
            tr.add(td)
        tbody.add(tr)

    table.add(tbody)

    print("=== Table Outer HTML ===")
    print(table.get_outer_html())
    print("\n=== Table Inner HTML ===")
    print(table.get_inner_html())

    print("\n=== Child count information ===")
    print(f"Table children count: {table.children_count}")
    print(f"Tbody children count: {tbody.children_count}")

    print("\n=== Visual Render ===")
    print(table.render())
