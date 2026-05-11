from node import LightTextNode
from element import LightElementNode, TableNode, TableRowNode
from commands import CommandManager, AddNodeCommand
from state import HiddenState, VisibleState
from visitor import StatsVisitor


if __name__ == "__main__":
    manager = CommandManager()

    table = TableNode(["table", "table-bordered"])

    thead = LightElementNode("thead", "block", "paired")
    manager.execute(AddNodeCommand(table, thead))
    
    tr_head = TableRowNode()
    manager.execute(AddNodeCommand(thead, tr_head))

    headers = ["ID", "Name", "Age"]
    for header in headers:
        th = LightElementNode("th", "inline", "paired", ["header-cell"])
        manager.execute(AddNodeCommand(th, LightTextNode(header)))
        manager.execute(AddNodeCommand(tr_head, th))

    tbody = LightElementNode("tbody", "block", "paired")
    manager.execute(AddNodeCommand(table, tbody))

    data = [(1, "Alice", 25)] 

    for row in data:
        tr = TableRowNode()
        for cell in row:
            td = LightElementNode("td", "inline", "paired", ["data-cell"])
            manager.execute(AddNodeCommand(td, LightTextNode(str(cell))))
            manager.execute(AddNodeCommand(tr, td))
        manager.execute(AddNodeCommand(tbody, tr))

    print("--- Початковий стан таблиці ---")
    print(table.render())

    print("\n--- Використання патерну State: Приховуємо заголовок (thead) ---")
    thead.set_state(HiddenState())
    print(table.render())

    print("\n--- Повертаємо заголовок (VisibleState) ---")
    thead.set_state(VisibleState())
    print(table.render())

    print("\nРобота ітератора (обхід дерева DFS):")
    for node in table.get_dfs_iterator():
        if hasattr(node, 'tag_name'):
            print(f" Вузол: <{node.tag_name}>")
        else:
            print(f"  Текст: {node.text}")
    print("\n--- Використання патерну Visitor: Статистика документа ---")
    stats_visitor = StatsVisitor()
    table.accept(stats_visitor)
    stats_visitor.display_report()
