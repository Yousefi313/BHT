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
        while current is not None:
            return_tokens.append(str(current.data))
            current = current.next

        if return_tokens:  # list is not empty
            return_str = ' --> '.join(return_tokens)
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
                current = current.next  # It stops at the last Node, where its next is assigned to None
            current.next = node  # There node will be added to the last

    def delete_by_data(self, data):
        """
        Return True if the data is found and deleted.
        Otherwise, return False.
        Works at the start, in the middle and at the end of the list.
        """
        current = self.head  # current holds the reference
        previous = None
        found = False

        # special case: head node already matches data
        if current is not None and current.data == data:
            self.head = current.next
            current.next = None  # detach the deleted node
            found = True

        # search for node in list (middle and end)
        while not found and current is not None:
            if current.data == data:
                previous.next = current.next
                current.next = None  # detach the deleted node
                found = True
            else:
                previous = current  # order important!!
                current = current.next

        return found

    # returning the length of the list
    def length_list(self):
        """this method reports the length of the list"""
        list_length = 0
        current = self.head
        while current is not None:
            list_length += 1
            current = current.next
        return list_length

    def delete_by_position(self, pos):
        """
        Delete the node at position pos (starting at 0).
        Return True on success, False if the position doesn't exist.
        """
        # 1. invalid position (also covers the empty list) -> stop immediately
        if pos < 0 or pos >= self.length_list():
            return False

        # 2. special case: delete the head
        if pos == 0:
            old_head = self.head
            self.head = old_head.next
            old_head.next = None
            return True

        # 3. walk forward until current is AT position pos
        previous = None
        current = self.head
        current_pos = 0
        while current_pos < pos:
            previous = current
            current = current.next
            current_pos += 1

        # 4. unlink current
        previous.next = current.next
        current.next = None
        return True



    def insert_at_position(self, node, pos):
        """
        Return True if the given node is inserted at the given position.
        Otherwise return False.
        Position numbers start at zero.
        Works for any valid position 0 .. length (start, middle, end),
        including on an empty list.
        """
        if pos < 0:  # invalid position
            return False

        # special case: insert at the start
        if pos == 0:
            node.next = self.head  # order important!!
            self.head = node
            return True

        # middle and end
        success = False
        current = self.head
        current_pos = 0
        previous = None

        # keep advancing till we reach the position;
        # current becomes None when we step past the last node (insert at end)
        while current_pos < pos and current is not None:
            previous = current  # order important!!
            current = current.next
            current_pos += 1

        if current_pos == pos:  # found the position
            previous.next = node  # order important!!
            node.next = current
            success = True
        # else: position not found, success remains False

        return success


if __name__ == '__main__':
    # tests from the lecture
    list3 = SinglyLinkedList()
    for value in (20, 50, 70, 80, 90):
        list3.add_to_tail(Node(value))
    print(list3)
    print(list3.length_list())
    # 20 --> 50 --> 70
    # print(list3.delete_by_data(50), list3)            # True 20 --> 70        (middle)
    # print(list3.insert_at_position(Node(50), 1), list3)  # True 20 --> 50 --> 70
    # print(list3.delete_by_data(20), list3)            # True 50 --> 70        (start)
    # print(list3.delete_by_data(40), list3)            # False 50 --> 70       (not found)
    # print(list3.delete_by_data(70), list3)            # True 50               (end)
    # print(list3.delete_by_data(50), list3)            # True empty list
    #
    # list4 = SinglyLinkedList()
    # print(list4.insert_at_position(Node(50), 2), list4)   # False empty list   (invalid)
    # print(list4.insert_at_position(Node(50), 0), list4)   # True 50            (empty, start)
    # print(list4.insert_at_position(Node(10), 0), list4)   # True 10 --> 50     (start)
    # print(list4.insert_at_position(Node(30), 1), list4)   # True 10 --> 30 --> 50   (middle)
    # print(list4.insert_at_position(Node(70), 3), list4)   # True 10 --> 30 --> 50 --> 70  (end)
    # print(list4.insert_at_position(Node(300), 5), list4)  # False (invalid)

list3.delete_by_position(3)
print(list3)

