# ===============================
# Linear Data Structures Toolkit
# ===============================


# ---------- Dynamic Array ----------
class DynamicArray:
    def __init__(self):
        self.capacity = 2
        self.size = 0
        self.arr = [None] * self.capacity

    def append(self, x):
        if self.size == self.capacity:
            self._resize()

        self.arr[self.size] = x
        self.size += 1

    def _resize(self):
        print(f"Resizing from {self.capacity} to {self.capacity * 2}")
        self.capacity *= 2
        new_arr = [None] * self.capacity

        for i in range(self.size):
            new_arr[i] = self.arr[i]

        self.arr = new_arr

    def pop(self):
        if self.size == 0:
            return "Array is empty"

        val = self.arr[self.size - 1]
        self.arr[self.size - 1] = None
        self.size -= 1
        return val

    def display(self):
        print(self.arr[:self.size], "Size:", self.size, "Capacity:", self.capacity)


# ---------- Singly Linked List ----------
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, x):
        new_node = Node(x)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, x):
        new_node = Node(x)

        if not self.head:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    def delete_by_value(self, x):
        temp = self.head

        if temp and temp.data == x:
            self.head = temp.next
            return

        prev = None
        while temp and temp.data != x:
            prev = temp
            temp = temp.next

        if not temp:
            print("Value not found")
            return

        prev.next = temp.next

    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


# ---------- Doubly Linked List ----------
class DoublyNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_after(self, target, x):
        temp = self.head

        while temp:
            if temp.data == target:
                new_node = DoublyNode(x)

                new_node.next = temp.next
                new_node.prev = temp

                if temp.next:
                    temp.next.prev = new_node

                temp.next = new_node
                return

            temp = temp.next

        print("Target not found")

    def delete_at_position(self, pos):
        if not self.head:
            return

        temp = self.head

        if pos == 0:
            self.head = temp.next
            if self.head:
                self.head.prev = None
            return

        for _ in range(pos):
            temp = temp.next
            if not temp:
                return

        if temp.prev:
            temp.prev.next = temp.next

        if temp.next:
            temp.next.prev = temp.prev

    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")


# ---------- Stack ----------
class Stack:
    def __init__(self):
        self.sll = SinglyLinkedList()

    def push(self, x):
        self.sll.insert_at_beginning(x)

    def pop(self):
        if not self.sll.head:
            return "Stack Empty"

        val = self.sll.head.data
        self.sll.head = self.sll.head.next
        return val

    def peek(self):
        if not self.sll.head:
            return "Stack Empty"

        return self.sll.head.data


# ---------- Queue ----------
class Queue:
    def __init__(self):
        self.head = None
        self.tail = None

    def enqueue(self, x):
        new_node = Node(x)

        if not self.tail:
            self.head = self.tail = new_node
            return

        self.tail.next = new_node
        self.tail = new_node

    def dequeue(self):
        if not self.head:
            return "Queue Empty"

        val = self.head.data
        self.head = self.head.next

        if not self.head:
            self.tail = None

        return val

    def front(self):
        if not self.head:
            return "Queue Empty"

        return self.head.data


# ---------- Parentheses Checker ----------
def is_balanced(expr):
    stack = Stack()
    pairs = {')': '(', '}': '{', ']': '['}

    for ch in expr:
        if ch in "({[":
            stack.push(ch)
        elif ch in ")}]":
            if stack.sll.head is None:
                return False
            if stack.peek() == pairs[ch]:
                stack.pop()
            else:
                return False

    return stack.sll.head is None


# ===============================
# MAIN DRIVER CODE
# ===============================
if __name__ == "__main__":
    print("Running LDST Toolkit...\n")

    # Dynamic Array
    print("=" * 40)
    print("Dynamic Array Test")
    print("=" * 40)

    da = DynamicArray()
    for i in range(10):
        da.append(i)
        da.display()

    print("Pop:", da.pop())
    print("Pop:", da.pop())
    print("Pop:", da.pop())
    da.display()

    # Singly Linked List
    print("\n" + "=" * 40)
    print("Singly Linked List Test")
    print("=" * 40)

    sll = SinglyLinkedList()
    sll.insert_at_beginning(3)
    sll.insert_at_beginning(2)
    sll.insert_at_beginning(1)
    sll.insert_at_end(4)
    sll.insert_at_end(5)
    sll.traverse()
    sll.delete_by_value(3)
    sll.traverse()

    # Doubly Linked List
    print("\n" + "=" * 40)
    print("Doubly Linked List Test")
    print("=" * 40)

    dll = DoublyLinkedList()

    first = DoublyNode(1)
    second = DoublyNode(2)
    third = DoublyNode(3)

    dll.head = first
    first.next = second
    second.prev = first
    second.next = third
    third.prev = second

    dll.traverse()
    dll.insert_after(2, 5)
    dll.traverse()
    dll.delete_at_position(1)
    dll.traverse()

    # Stack
    print("\n" + "=" * 40)
    print("Stack Test")
    print("=" * 40)

    st = Stack()
    st.push(10)
    st.push(20)
    st.push(30)
    print("Peek:", st.peek())
    print("Pop:", st.pop())
    print("Pop:", st.pop())

    # Queue
    print("\n" + "=" * 40)
    print("Queue Test")
    print("=" * 40)

    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    print("Front:", q.front())
    print("Dequeue:", q.dequeue())
    print("Dequeue:", q.dequeue())

    # Parentheses Checker
    print("\n" + "=" * 40)
    print("Parentheses Test")
    print("=" * 40)

    tests = ["([])", "([)]", "(((", ""]
    for t in tests:
        print(t, "->", is_balanced(t))