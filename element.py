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

    def accept(self, visitor):
        """Реалізація accept для елемента-вузла."""
        visitor.visit_element_node(self)
        for child in self.children:
            child.accept(visitor)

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
        """Шаблонний метод рендерингу."""
        rendered_children = self._render_children_list()
        
        # Якщо немає дітей, повертаємо пустий рядок (або специфічне для тегу значення)
        if not rendered_children:
            return ""

        # Крок 1: Об'єднуємо дітей за допомогою роздільника
        content = self._get_separator().join(rendered_children)
        
        # Крок 2: Застосовуємо декорації (рамки, лінії тощо)
        return self._apply_decorations(content)

    def _render_children_list(self) -> List[str]:
        """Крок: Отримання списку відрендерених нащадків."""
        return [child.render() for child in self.children if child.render().strip()]

    def _get_separator(self) -> str:
        """Крок-хук: Визначає роздільник між елементами."""
        return "\n" if self.display_type == "block" else ""

    def _apply_decorations(self, content: str) -> str:
        """Крок-хук: Додає візуальні елементи навколо контенту."""
        return content


class TableNode(LightElementNode):
    def __init__(self, css_classes: Optional[List[str]] = None):
        super().__init__("table", "block", "paired", css_classes)

    def _apply_decorations(self, content: str) -> str:
        """Перевизначення кроку: додаємо лінію внизу таблиці."""
        first_line_len = len(content.split('\n')[0]) if content else 0
        return content + "\n" + "-" * first_line_len


class TableRowNode(LightElementNode):
    def __init__(self, css_classes: Optional[List[str]] = None):
        super().__init__("tr", "block", "paired", css_classes)

    def _get_separator(self) -> str:
        """Перевизначення кроку: комірки в рядку розділяємо пробілом з рискою."""
        return " | "

    def _render_children_list(self) -> List[str]:
        """Перевизначення кроку: додаємо падінг для комірок."""
        rendered = super()._render_children_list()
        return [f"{cell:<10}" for cell in rendered]

    def _apply_decorations(self, content: str) -> str:
        """Перевизначення кроку: додаємо рамки та верхню лінію."""
        row_str = "| " + content + " |"
        return "-" * len(row_str) + "\n" + row_str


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
