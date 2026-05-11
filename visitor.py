from abc import ABC, abstractmethod

class NodeVisitor(ABC):
    """Інтерфейс відвідувача."""
    @abstractmethod
    def visit_element_node(self, node):
        pass

    @abstractmethod
    def visit_text_node(self, node):
        pass


class StatsVisitor(NodeVisitor):
    """Відвідувач, що збирає статистику про дерево."""
    def __init__(self):
        self.element_count = 0
        self.text_node_count = 0
        self.total_text_length = 0
        self.tags = set()

    def visit_element_node(self, node):
        self.element_count += 1
        self.tags.add(node.tag_name)

    def visit_text_node(self, node):
        self.text_node_count += 1
        self.total_text_length += len(node.text)

    def display_report(self):
        print("--- Звіт StatsVisitor ---")
        print(f"Всього елементів (тегів): {self.element_count}")
        print(f"Унікальні теги: {', '.join(self.tags)}")
        print(f"Текстових вузлів: {self.text_node_count}")
        print(f"Загальна довжина тексту: {self.total_text_length} символів")
