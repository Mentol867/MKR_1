from __future__ import annotations
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from node import LightNode


class LightElementIterator:
    """Ітератор для обходу дерева LightHTML у глибину (DFS)."""

    def __init__(self, root: LightNode):
        self.stack: List[LightNode] = [root]

    def __iter__(self) -> LightElementIterator:
        return self

    def __next__(self) -> LightNode:
        if not self.stack:
            raise StopIteration

        current_node = self.stack.pop()

        if hasattr(current_node, 'children'):
            # Додаємо дітей у стек 
            for child in reversed(current_node.children):
                self.stack.append(child)

        return current_node
