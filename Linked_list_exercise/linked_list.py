class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, head):
        self.head = head

    def append(self, value):
        """Appending the node at the end of the list"""
        new_node = Node(value)
        temp = self.head

        while temp.next:
            temp = temp.next
        else:
            temp.next = new_node

    def __str__(self):
        """Printing the list"""
        _str = "Head --> "
        temp = self.head

        while temp.next:
            _str += str(temp.value) + " --> "
            temp = temp.next
        else:
            _str += str(temp.value) + " --> None"

        return _str

    def __len__(self):
        """Printing the length of the list"""
        temp = self.head
        length = 0

        while temp.next:
            length += 1
            temp = temp.next
        else:
            length += 1
        return length

    def insert(self, value, index=None):
        """Inserting the node
            At the end, if index is none, or it's greater than the length of the list.
            At the beginning, if the index is negative.
            At the given position."""
        if index is None or index > len(self): # Inserting node at the end, if index is not given, or it's bigger than list length
            self.append(value)
        elif index <= 0: # Inserting node at the beginning, if index is negative
            new_node = Node(value)
            new_node.next = self.head
            self.head = new_node
        else: # Inserting node at the given node
            new_node = Node(value)
            pre = temp = self.head
            temp = temp.next
            index -= 1

            while index > 0:
                pre = temp
                temp = temp.next
                index -= 1
            else:
                new_node.next = temp
                pre.next = new_node


if __name__ == "__main__":
    first = Node(15)
    ml = LinkedList(first)
    ml.append(5)
    ml.append(3)
    ml.append(66)
    ml.append(4)

    print(f"Length of the list is: {len(ml)}")
    print(f"Before insertion: {ml}")
    print(f"Before insertion: {ml}")
    # ml.insert(313, 2)
    ml.insert(76,5)
    print(f"After insertion: {ml}")