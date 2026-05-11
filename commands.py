import datetime
from node import LightNode
from element import LightElementNode


class Command:
    """Базовий клас для всіх команд."""
    def execute(self):
        raise NotImplementedError

    def undo(self):
        raise NotImplementedError

    def get_log_message(self) -> str:
        raise NotImplementedError


class AddNodeCommand(Command):
    """Команда для додавання вузла до батьківського елемента."""
    def __init__(self, parent: LightElementNode, child: LightNode):
        self.parent = parent
        self.child = child
        self.timestamp = None

    def execute(self):
        self.parent.add(self.child)
        self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def undo(self):
        self.parent.remove(self.child)

    def get_log_message(self) -> str:
        child_info = f"<{self.child.tag_name}>" if hasattr(self.child, 'tag_name') else f"текст '{self.child.text[:15]}...'"
        return f"[{self.timestamp}] ДОДАНО: {child_info} в <{self.parent.tag_name}>"


class RemoveNodeCommand(Command):
    """Команда для видалення вузла."""
    def __init__(self, parent: LightElementNode, child: LightNode):
        self.parent = parent
        self.child = child
        self.timestamp = None
        self.index = -1

    def execute(self):
        if self.child in self.parent.children:
            self.index = self.parent.children.index(self.child)
            self.parent.remove(self.child)
            self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def undo(self):
        if self.index != -1:
            self.parent.children.insert(self.index, self.child)

    def get_log_message(self) -> str:
        child_info = f"<{self.child.tag_name}>" if hasattr(self.child, 'tag_name') else "текстовий вузол"
        return f"[{self.timestamp}] ВИДАЛЕНО: {child_info} з <{self.parent.tag_name}>"


class CommandManager:
    """Менеджер команд, що відповідає за історію та логування у файл."""
    def __init__(self, log_file="commands.log"):
        self.history = []
        self.log_file = log_file
        # Очищуємо лог 
        with open(self.log_file, "w", encoding="utf-8") as f:
            f.write("Початок логування \n")

    def _log(self, message: str):
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(message + "\n")

    def execute(self, command: Command):
        command.execute()
        self.history.append(command)
        self._log(command.get_log_message())

    def undo(self):
        if self.history:
            command = self.history.pop()
            msg = f"СКАСОВАНО: {command.get_log_message()}"
            command.undo()
            self._log(msg)
            return True
        return False
