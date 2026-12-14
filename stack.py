from typing import Generic, TypeVar
from collections import deque

T = TypeVar("T")


class StackEmptyError(IndexError):
    """Raised when popping or peeking at an empty stack."""


class Stack(Generic[T]):
    """A generic last-in, first-out (LIFO) stack."""

    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        """Add an item to the top of the stack."""
        self._items.append(item)

    def pop(self) -> T:
        """Remove and return the top item from the stack."""
        if self.is_empty():
            raise StackEmptyError("Cannot pop from an empty stack")
        return self._items.pop()

    def peek(self) -> T:
        """Return the top item without removing it."""
        if self.is_empty():
            raise StackEmptyError("Cannot peek at an empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Return True if the stack contains no items."""
        return len(self._items) == 0