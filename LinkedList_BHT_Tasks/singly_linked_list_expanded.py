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
        # Keep searching as long as we haven't found the item yet AND we haven't fallen off the end of the list.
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



    # Inserting node using position
    def insert_at_position(self, node, pos):
        # invalid position
        if pos < 0:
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

    # The reverse methods reverses the list
    def reverse(self):
        previous = None
        current = self.head
        while current is not None:
            next_node = current.next  # 1. save the rest
            current.next = previous  # 2. flip the arrow
            previous = current  # 3. move previous forward
            current = next_node  # 4. move current forward
        self.head = previous

    # Deleting nodes by data, with an optional max number of deletions
    def delete_by_data_multiple(self, data, max_deletions=None):
        """
        Delete nodes containing data, at most max_deletions of them
        (all of them if max_deletions is None).
        Return the number of nodes deleted.
        """
        deleted = 0
        previous = None
        current = self.head

        while current is not None and (max_deletions is None or deleted < max_deletions):
            if current.data == data:
                next_node = current.next
                if previous is None:  # deleting the head
                    self.head = next_node
                else:  # deleting in the middle or at the end
                    previous.next = next_node
                current.next = None  # detach the deleted node
                current = next_node  # move only current; previous stays
                deleted += 1
            else:
                previous = current  # order important!!
                current = current.next

        return deleted


if __name__ == '__main__':
    print('===== Task 1: length_list =====')
    list1 = SinglyLinkedList()
    print(list1, '| length:', list1.length_list())          # empty list | 0
    list1.add_to_tail(Node(10))
    print(list1, '| length:', list1.length_list())          # 10 | 1
    for value in (20, 30, 40, 50):
        list1.add_to_tail(Node(value))
    print(list1, '| length:', list1.length_list())          # 10 --> ... --> 50 | 5

    print('\n===== Task 2: delete_by_position =====')
    list2 = SinglyLinkedList()
    print(list2.delete_by_position(0), list2)                # False empty list
    for value in (10, 20, 30, 40, 50):
        list2.add_to_tail(Node(value))
    print(list2)                                             # 10 --> 20 --> 30 --> 40 --> 50
    print(list2.delete_by_position(10), list2)               # False (not available)
    print(list2.delete_by_position(-1), list2)               # False (negative)
    print(list2.delete_by_position(5), list2)                # False (pos == length)
    print(list2.delete_by_position(2), list2)                # True 10 --> 20 --> 40 --> 50 (middle)
    print(list2.delete_by_position(0), list2)                # True 20 --> 40 --> 50        (start)
    print(list2.delete_by_position(2), list2)                # True 20 --> 40               (end)
    print(list2.delete_by_position(1), list2)                # True 20
    print(list2.delete_by_position(0), list2)                # True empty list (last node)
    print('length:', list2.length_list())                    # 0

    print('\n===== Lecture methods: insert_at_position / delete_by_data =====')
    list3 = SinglyLinkedList()
    print(list3.insert_at_position(Node(50), 2), list3)      # False empty list (invalid)
    print(list3.insert_at_position(Node(50), 0), list3)      # True 50          (empty, start)
    print(list3.insert_at_position(Node(10), 0), list3)      # True 10 --> 50   (start)
    print(list3.insert_at_position(Node(30), 1), list3)      # True 10 --> 30 --> 50 (middle)
    print(list3.insert_at_position(Node(70), 3), list3)      # True 10 --> 30 --> 50 --> 70 (end)
    print(list3.insert_at_position(Node(300), 10), list3)    # False (not available)
    print(list3.delete_by_data(30), list3)                   # True 10 --> 50 --> 70 (middle)
    print(list3.delete_by_data(10), list3)                   # True 50 --> 70        (start)
    print(list3.delete_by_data(70), list3)                   # True 50               (end)
    print(list3.delete_by_data(40), list3)                   # False 50              (not found)

    print('\n===== Optional 1: reverse =====')
    list4 = SinglyLinkedList()
    list4.reverse()
    print(list4)                                             # empty list
    list4.add_to_tail(Node(1))
    list4.reverse()
    print(list4)                                             # 1
    for value in (2, 3, 4, 5):
        list4.add_to_tail(Node(value))
    print(list4)                                             # 1 --> 2 --> 3 --> 4 --> 5
    list4.reverse()
    print(list4)                                             # 5 --> 4 --> 3 --> 2 --> 1
    list4.reverse()
    print(list4)                                             # 1 --> 2 --> 3 --> 4 --> 5 (back again)

    print('\n===== Optional 2: delete_by_data_multiple =====')
    list5 = SinglyLinkedList()
    for value in (5, 1, 5, 2, 5, 3, 5):
        list5.add_to_tail(Node(value))
    print(list5)                                             # 5 --> 1 --> 5 --> 2 --> 5 --> 3 --> 5
    print(list5.delete_by_data_multiple(5, 2), list5)        # 2  1 --> 2 --> 5 --> 3 --> 5
    print(list5.delete_by_data_multiple(42), list5)          # 0  (not found)
    print(list5.delete_by_data_multiple(5, 0), list5)        # 0  (max 0 -> nothing deleted)
    print(list5.delete_by_data_multiple(5), list5)           # 2  1 --> 2 --> 3 (delete all)

    list6 = SinglyLinkedList()
    for value in (7, 7, 7):
        list6.add_to_tail(Node(value))
    print(list6.delete_by_data_multiple(7), list6)           # 3 empty list (all nodes)
    print(list6.delete_by_data_multiple(7), list6)           # 0 empty list