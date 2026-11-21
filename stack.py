
from typing import Generic, TypeVar

T = TypeVar("T")


class StackEmptyError(Exception):
    """Raised when accessing an empty stack."""


class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if self.is_empty():
            raise StackEmptyError("Cannot pop from an empty stack")

        return self._items.pop()

    def peek(self) -> T:
        if self.is_empty():
            raise StackEmptyError("Cannot peek at an empty stack")

        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0
