from typing import List, Optional
from node import LightNode
from iterator import LightElementIterator
from state import NodeState, VisibleState

class LightElementNode(LightNode):
    """Вузол-елемент, що може містити інші вузли."""

    def __init__(self, tag_name: str, display_type: str, closing_type: str, css_classes: Optional[List[str]] = None):
        self.tag_name = tag_name
        self.display_type = display_type
        self.closing_type = closing_type  
        self.css_classes = css_classes if css_classes is not None else []
        self.children: List[LightNode] = []
        self.state: NodeState = VisibleState() # Початковий стан

    def set_state(self, state: NodeState):
        self.state = state

    def add(self, node: LightNode):
        self.children.append(node)

    def remove(self, node: LightNode):
        self.children.remove(node)

    def __iter__(self):
        """Реалізація стандартного ітератора для перебору прямих нащадків."""
        return iter(self.children)

    def get_dfs_iterator(self) -> LightElementIterator:
        """Повертає ітератор для повного обходу дерева (DFS)."""
        return LightElementIterator(self)

    @property
    def children_count(self) -> int:
        return len(self.children)

    def get_inner_html(self, depth: int = 0) -> str:
        if self.display_type == "block":
            return "\n".join(child.get_outer_html(depth) for child in self.children)
        else:
            return "".join(child.get_outer_html(depth) for child in self.children)

    def get_outer_html(self, depth: int = 0) -> str:
        """Делегуємо виклик поточному стану."""
        return self.state.get_outer_html(self, depth)

    def _get_outer_html_base(self, depth: int = 0) -> str:
        """Оригінальна логіка формування HTML."""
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
        """Делегуємо виклик поточному стану."""
        return self.state.render(self)

    def _render_base(self) -> str:
        """Оригінальна логіка рендерінгу."""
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
