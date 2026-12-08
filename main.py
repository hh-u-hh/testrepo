"""
Data Structures Assignment - Starter Code
Instructions: Complete all methods marked with `TODO`.
Run this file directly to execute the built-in test suite.
"""

from typing import Any, Optional


class Node:
    """Represents a single node in a linked structure."""

    def __init__(self, data: Any, next_node: Optional["Node"] = None) -> None:
        self.data = data
        self.next = next_node


class SinglyLinkedList:
    """A standard singly linked list implementation."""

    def __init__(self) -> None:
        self.head: Optional[Node] = None
        self._size: int = 0

    def is_empty(self) -> bool:
        """Returns True if the list has no elements, False otherwise."""
        # TODO: Implement this method
        raise NotImplementedError

    def __len__(self) -> int:
        """Returns the number of elements in the list."""
        return self._size

    def prepend(self, data: Any) -> None:
        """Inserts a new element at the beginning of the list. O(1)"""
        # TODO: Implement this method
        raise NotImplementedError

    def append(self, data: Any) -> None:
        """Inserts a new element at the end of the list. O(n)"""
        # TODO: Implement this method
        raise NotImplementedError

    def delete(self, data: Any) -> bool:
        """
        Deletes the first occurrence of `data` from the list.
        Returns True if found and deleted, False otherwise. O(n)
        """
        # TODO: Implement this method
        raise NotImplementedError

    def find(self, data: Any) -> bool:
        """Returns True if `data` exists in the list, False otherwise. O(n)"""
        # TODO: Implement this method
        raise NotImplementedError

    def to_list(self) -> list[Any]:
        """Helper method to convert the linked list into a Python list."""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result


class Stack:
    """A Last-In, First-Out (LIFO) stack implementation."""

    def __init__(self) -> None:
        self._items: list[Any] = []

    def is_empty(self) -> bool:
        """Returns True if the stack is empty."""
        # TODO: Implement this method
        raise NotImplementedError

    def push(self, item: Any) -> None:
        """Adds an item to the top of the stack. O(1)"""
        # TODO: Implement this method
        raise NotImplementedError

    def pop(self) -> Any:
        """
        Removes and returns the top item from the stack.
        Raises IndexError if the stack is empty. O(1)
        """
        # TODO: Implement this method
        raise NotImplementedError

    def peek(self) -> Any:
        """
        Returns the top item without removing it.
        Raises IndexError if the stack is empty. O(1)
        """
        # TODO: Implement this method
        raise NotImplementedError

    def __len__(self) -> int:
        return len(self._items)


class Queue:
    """A First-In, First-Out (FIFO) queue implementation."""

    def __init__(self) -> None:
        # Hint: Consider using collections.deque or Nodes for O(1) dequeue
        self._items: list[Any] = []

    def is_empty(self) -> bool:
        """Returns True if the queue is empty."""
        # TODO: Implement this method
        raise NotImplementedError

    def enqueue(self, item: Any) -> None:
        """Adds an item to the back of the queue."""
        # TODO: Implement this method
        raise NotImplementedError

    def dequeue(self) -> Any:
        """
        Removes and returns the item at the front of the queue.
        Raises IndexError if the queue is empty.
        """
        # TODO: Implement this method
        raise NotImplementedError

    def front(self) -> Any:
        """
        Returns the front item without removing it.
        Raises IndexError if the queue is empty.
        """
        # TODO: Implement this method
        raise NotImplementedError

    def __len__(self) -> int:
        return len(self._items)


# =====================================================================
# Basic Test Suite
# =====================================================================
def run_tests() -> None:
    print("Running Data Structures Tests...\n")

    # 1. Test SinglyLinkedList
    try:
        ll = SinglyLinkedList()
        assert ll.is_empty() is True
        ll.append(10)
        ll.append(20)
        ll.prepend(5)
        assert ll.to_list() == [5, 10, 20]
        assert len(ll) == 3
        assert ll.find(10) is True
        assert ll.find(99) is False
        assert ll.delete(10) is True
        assert ll.to_list() == [5, 20]
        assert len(ll) == 2
        print("[PASS] SinglyLinkedList")
    except NotImplementedError:
        print("[SKIP] SinglyLinkedList (Not yet implemented)")
    except AssertionError as e:
        print(f"[FAIL] SinglyLinkedList: {e}")

    # 2. Test Stack
    try:
        stack = Stack()
        assert stack.is_empty() is True
        stack.push("a")
        stack.push("b")
        assert stack.peek() == "b"
        assert stack.pop() == "b"
        assert stack.pop() == "a"
        assert stack.is_empty() is True
        print("[PASS] Stack")
    except NotImplementedError:
        print("[SKIP] Stack (Not yet implemented)")
    except AssertionError as e:
        print(f"[FAIL] Stack: {e}")

    # 3. Test Queue
    try:
        queue = Queue()
        assert queue.is_empty() is True
        queue.enqueue(1)
        queue.enqueue(2)
        assert queue.front() == 1
        assert queue.dequeue() == 1
        assert queue.dequeue() == 2
        assert queue.is_empty() is True
        print("[PASS] Queue")
    except NotImplementedError:
        print("[SKIP] Queue (Not yet implemented)")
    except AssertionError as e:
        print(f"[FAIL] Queue: {e}")


if __name__ == "__main__":
    run_tests()
