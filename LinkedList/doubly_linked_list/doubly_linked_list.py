class NodeDouble:
    def __init__(self, data):
        self.data = data
        self.previous = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def __repr__(self):
        return_tokens = []
        current = self.head
        while current is not None:
            return_tokens.append(str(current.data))
            current = current.next

        if return_tokens:  # list is not empty
            return_str = ' <--> '.join(return_tokens)
        else:
            return_str = 'empty list'
        return return_str

    def add_to_tail(self, node):
        """Append the given node at the end of the list."""
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:  # stop ON the last node
                current = current.next
            node.previous = current  # link in both directions
            current.next = node

    def delete_by_data(self, data):
        """
        Return True if the data is found and deleted.
        Otherwise return False.
        Works at the start, in the middle and at the end of the list.
        """
        found = False

        # at the start: head node already matches data
        if self.head is not None and self.head.data == data:
            new_head = self.head.next  # order important!!
            self.head.next = None
            self.head.previous = None
            if new_head is not None:  # prior to deletion, list has at least 2 nodes
                new_head.previous = None  # the new head has no previous node
            self.head = new_head  # None if the list is now empty
            found = True

        # middle and end
        else:
            current_node = self.head
            previous_node = None  # to avoid confusion:
            # previous_node is a node
            # some_node.previous is an attribute

            # search for node in list
            while not found and current_node is not None:
                if current_node.data == data:
                    if current_node.next is None:  # end
                        previous_node.next = None
                        current_node.previous = None
                    else:  # middle
                        previous_node.next = current_node.next
                        current_node.next.previous = previous_node
                        current_node.previous = None
                        current_node.next = None
                    found = True
                else:  # matching data not yet found, advance one step
                    previous_node = current_node  # order important!!
                    current_node = current_node.next

        return found


if __name__ == '__main__':
    # tests from the lecture
    list5 = DoublyLinkedList()
    for value in (10, 20, 30, 40, 50, 60):
        list5.add_to_tail(NodeDouble(value))
    print(list5)                               # 10 <--> 20 <--> 30 <--> 40 <--> 50 <--> 60
    print(list5.head.next.next.previous.data)  # 20
    print(list5.delete_by_data(100), list5)    # False (not found)
    print(list5.delete_by_data(10), list5)     # True 20 <--> 30 <--> 40 <--> 50 <--> 60  (start)
    print(list5.delete_by_data(40), list5)     # True 20 <--> 30 <--> 50 <--> 60          (middle)
    print(list5.delete_by_data(60), list5)     # True 20 <--> 30 <--> 50                  (end)
    list5.delete_by_data(20)                   # start
    list5.delete_by_data(50)                   # end
    print(list5)                               # 30
    print(list5.delete_by_data(100), list5)    # False 30   (1 node, not found)
    print(list5.delete_by_data(30), list5)     # True empty list
    print(list5.delete_by_data(100), list5)    # False empty list
