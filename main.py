from node import LightTextNode
from element import LightElementNode
from commands import CommandManager, AddNodeCommand


if __name__ == "__main__":
    manager = CommandManager()

    table = LightElementNode("table", "block", "paired", ["table", "table-bordered"])

    thead = LightElementNode("thead", "block", "paired")
    manager.execute(AddNodeCommand(table, thead))
    
    tr_head = LightElementNode("tr", "block", "paired")
    manager.execute(AddNodeCommand(thead, tr_head))

    headers = ["ID", "Name", "Age"]
    for header in headers:
        th = LightElementNode("th", "inline", "paired", ["header-cell"])
        manager.execute(AddNodeCommand(th, LightTextNode(header)))
        manager.execute(AddNodeCommand(tr_head, th))

    tbody = LightElementNode("tbody", "block", "paired")
    manager.execute(AddNodeCommand(table, tbody))

    data = [(1, "Alice", 25)] # Додамо один рядок для прикладу

    for row in data:
        tr = LightElementNode("tr", "block", "paired")
        for cell in row:
            td = LightElementNode("td", "inline", "paired", ["data-cell"])
            manager.execute(AddNodeCommand(td, LightTextNode(str(cell))))
            manager.execute(AddNodeCommand(tr, td))
        manager.execute(AddNodeCommand(tbody, tr))

    print("Стан до скасування ")
    print(table.render())

    print("\nСкасовуємо останню дію (додавання рядка)...")
    manager.undo()
    
    print("\nСтан після скасування ")
    print(table.render())

    print("\nРобота ітератора (обхід дерева DFS):")
    for node in table.get_dfs_iterator():
        if hasattr(node, 'tag_name'):
            print(f" Вузол: <{node.tag_name}>")
        else:
            print(f"  Текст: {node.text}")

    print("\nТакож всі команди зберігаються в 'commands.log'")
