from node import LightTextNode
from element import LightElementNode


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

    print("=== Демонстрація DFS ітератора ===")
    print("Обхід усіх вузлів дерева:")
    for node in table.get_dfs_iterator():
        if hasattr(node, 'tag_name'):
            print(f" Вузол: <{node.tag_name}>")
        else:
            print(f"  Текст: {node.text}")


    print("\n=== Візуальний рендер ===")
    print(table.render())
