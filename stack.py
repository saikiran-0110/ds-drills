class StackEmptyError(Exception):
    """Raised when trying to remove or inspect an item from an empty stack."""

class Stack:
    def __init__(self) -> None:
        self.items: list[int] = []

    def push(self, item: int) -> None:
        self.items.append(item)

    def pop(self) -> int:
        if self.is_empty():
            raise StackEmptyError("Cannot pop from an empty stack")

        return self.items.pop()

    def peek(self) -> int:
        if self.is_empty():
            raise StackEmptyError("Cannot peek at an empty stack")

        return self.items[-1]

    def is_empty(self) -> bool:
        return len(self.items) == 0          