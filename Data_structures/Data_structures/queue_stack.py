# Node class — fundamental building block of linked list
class Node:
    def __init__(self, data):
        self.data = data  # store the data
        self.next = None  # pointer to the next node


class LinkedList:
    def __init__(self):
        self.head = None  # start of the list
        self.tail = None  # end of the list (for queue efficiency)

    # ----- Stack operations -----
    def push(self, data):
        """Add element to the front (top of stack)."""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        if self.tail is None:  # first element
            self.tail = new_node

    def pop(self):
        """Remove element from the front (top of stack)."""
        if self.head is None:
            raise IndexError("Pop from empty stack")
        popped_data = self.head.data
        self.head = self.head.next
        if self.head is None:  # list became empty
            self.tail = None
        return popped_data

    # ----- Queue operations -----
    def enqueue(self, data):
        """Add element to the end (rear of queue)."""
        new_node = Node(data)
        if self.tail:
            self.tail.next = new_node
        self.tail = new_node
        if self.head is None:  # first element
            self.head = new_node

    def dequeue(self):
        """Remove element from the front (front of queue)."""
        if self.head is None:
            raise IndexError("Dequeue from empty queue")
        dequeued_data = self.head.data
        self.head = self.head.next
        if self.head is None:  # list became empty
            self.tail = None
        return dequeued_data

    # ----- Utility -----
    def display(self):
        """Print all elements for teaching/demo purposes."""
        elems = []
        current = self.head
        while current:
            elems.append(str(current.data))
            current = current.next
        print(" -> ".join(elems) if elems else "Empty")


# ------------------- DEMONSTRATION -------------------

# Stack example
print("STACK DEMO")
stack = LinkedList()
stack.push(10)
stack.push(20)
stack.push(30)
stack.push(40)
stack.display()
print('Data at the head:', stack.head.data)
print('Data at the tail:', stack.tail.data)
print("Pop:", stack.pop())
print('Data at the head:', stack.head.data)
print('Data at the tail:', stack.tail.data)
stack.display()

print("\nQUEUE DEMO")
queue = LinkedList()
queue.enqueue("A")
queue.enqueue("B")
queue.enqueue("C")
queue.enqueue("D")
queue.display()
print('Data at the head:', queue.head.data)
print('Data at the tail:', queue.tail.data)
print("Dequeue:", queue.dequeue())
print('Data at the head:', queue.head.data)
print('Data at the tail:', queue.tail.data)
print("Dequeue:", queue.dequeue())
print('Data at the head:', queue.head.data)
print('Data at the tail:', queue.tail.data)
queue.display()

