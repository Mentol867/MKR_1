from abc import ABC, abstractmethod

class NodeState(ABC):
    """Базовий клас стану для вузла."""

    @abstractmethod
    def get_outer_html(self, node, depth: int) -> str:
        pass

    @abstractmethod
    def render(self, node) -> str:
        pass


class VisibleState(NodeState):
    """Стан, коли вузол видимий і відображається нормально."""

    def get_outer_html(self, node, depth: int) -> str:
        # Викликаємо "оригінальну" логіку, яку ми перенесемо в приватний метод вузла
        return node._get_outer_html_base(depth)

    def render(self, node) -> str:
        # Викликаємо "оригінальну" логіку рендерінгу
        return node._render_base()


class HiddenState(NodeState):
    """Стан, коли вузол прихований і не відображається."""

    def get_outer_html(self, node, depth: int) -> str:
        return ""

    def render(self, node) -> str:
        return ""
