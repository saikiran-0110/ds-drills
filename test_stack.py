import pytest

from stack import Stack, StackEmptyError

def test_push_and_pop():
    stack = Stack()

    stack.push(10)
    stack.push(20)

    assert stack.pop() == 20
    assert stack.pop() == 10

def test_peek():
    stack = Stack()
    stack.push(50)

    assert stack.peek() == 50
    assert stack.peek() == 50  # Peek doesn't remove the item

def test_is_empty():
    stack = Stack()

    assert stack.is_empty() is True

    stack.push(10)

    assert stack.is_empty() is False

def test_pop_empty_stack():
    stack = Stack()

    with pytest.raises(StackEmptyError):
        stack.pop()

def test_peek_empty_stack():
    stack = Stack()

    with pytest.raises(StackEmptyError):
        stack.peek()           