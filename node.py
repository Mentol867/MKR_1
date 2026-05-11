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

    def accept(self, visitor):
        """Метод для підтримки патерна Відвідувач."""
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

    def accept(self, visitor):
        visitor.visit_text_node(self)
