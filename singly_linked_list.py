class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def __repr__(self):
        return_tokens = []
        current = self.head
        while current is not None:  #  while current != None
            return_tokens.append(str(current.data))
            current = current.next

        if return_tokens:  # list is not empty
            return_str = ' --> '.join(return_tokens)
        else:
            return_str = 'empty list'
        return return_str

    # Adding Node to the tail
    def add_to_tail(self, node):
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node

    #  Deleting Node by data
    def delete_by_data(self, data):
        """
        Return True if the data is found and deleted.
        Otherwise return False.
        """
        current = self.head
        previous = None
        found = False

        # special case: head node already matches data
        if current is not None and current.data == data:
            self.head = current.next
            current.next = None
            found = True

        # search for element in list
        while not found and current is not None:
            if current.data == data:
                previous.next = current.next
                current.next = None
                found = True
            else:
                previous = current  # order important!!
                current = current.next

        return found

    #  Inserting data at a given position
    def insert_at_position(self, node, pos):
        """
        Return True if the given node is inserted at the given position.
        Otherwise return False.
        Position numbers start at zero.
        Works for the head (pos 0), the middle, and the end (pos == length),
        including on an empty list.
        """
        if pos < 0:
            return False

        # special case: insert at the head
        if pos == 0:
            node.next = self.head
            self.head = node
            return True

        success = False
        current = self.head
        current_pos = 0
        previous = None

        # keep advancing till we reach the position (current may become
        # None, which means we are just past the last node: insert at end)
        while current_pos < pos and current is not None:
            previous = current  # order important!!
            current = current.next
            current_pos += 1

        if current_pos == pos:  # found the position
            previous.next = node
            node.next = current
            success = True
        # else: position not found, success remains False

        return success

my_singly_linked_list = SinglyLinkedList()
my_singly_linked_list.add_to_tail(Node(5))
my_singly_linked_list.add_to_tail(Node(10))
my_singly_linked_list.add_to_tail(Node(15))
my_singly_linked_list.add_to_tail(Node(20))
my_singly_linked_list.add_to_tail(Node(25))
my_singly_linked_list.add_to_tail(Node(30))
print(my_singly_linked_list)