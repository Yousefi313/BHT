class NodeDouble:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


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
            return_str = ' <-> '.join(return_tokens)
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
            current.next = node  # forward link
            node.prev = current  # backward link

    # ---------------------------------------------------------------
    # Task 1: length of the list
    # ---------------------------------------------------------------
    def length_list(self):
        """Return the number of nodes in the list."""
        list_length = 0
        current = self.head
        while current is not None:
            list_length += 1
            current = current.next
        return list_length

    # ---------------------------------------------------------------
    # Task 2: print from back to front
    # ---------------------------------------------------------------
    def print_backwards(self):
        """
        Print the content of the list from back to front.
        First traverse forward to the last node (using next),
        then traverse backwards (using prev).
        """
        if self.head is None:
            print('empty list')
            return

        # 1. walk forward to the last node
        current = self.head
        while current.next is not None:
            current = current.next

        # 2. walk backwards using prev
        return_tokens = []
        while current is not None:
            return_tokens.append(str(current.data))
            current = current.prev

        print(' <-> '.join(return_tokens))

    # ---------------------------------------------------------------
    # Task 3: insert at position
    # ---------------------------------------------------------------
    def insert_at_position(self, node, pos):
        """
        Insert the given node at position pos (starting at 0).
        Valid positions are 0 .. length (length = append at the end).
        Return True on success, False if the position is not available.
        """
        # 1. invalid position -> stop immediately
        if pos < 0 or pos > self.length_list():
            return False

        # 2. special case: insert at the start (also covers the empty list)
        if pos == 0:
            node.next = self.head
            node.prev = None
            if self.head is not None:
                self.head.prev = node
            self.head = node
            return True

        # 3. walk forward until previous is the node BEFORE position pos
        previous = self.head
        current_pos = 0
        while current_pos < pos - 1:
            previous = previous.next
            current_pos += 1

        # 4. link the new node between previous and previous.next
        following = previous.next  # None if we insert at the end
        node.prev = previous  # order important!!
        node.next = following
        previous.next = node
        if following is not None:  # middle: fix the backward link
            following.prev = node
        return True

    # ---------------------------------------------------------------
    # Optional 1: delete by position
    # ---------------------------------------------------------------
    def delete_by_position(self, pos):
        """
        Delete the node at position pos (starting at 0).
        Return True on success, False if the position doesn't exist.
        """
        # 1. invalid position (also covers the empty list)
        if pos < 0 or pos >= self.length_list():
            return False

        # 2. walk forward until current is AT position pos
        current = self.head
        current_pos = 0
        while current_pos < pos:
            current = current.next
            current_pos += 1

        # 3. unlink current
        self._unlink(current)
        return True

    # ---------------------------------------------------------------
    # Optional 2: delete by data with optional max number of deletions
    # ---------------------------------------------------------------
    def delete_by_data(self, data, max_deletions=None):
        """
        Delete nodes containing data.
        max_deletions=None (default) deletes ALL matching nodes,
        otherwise at most max_deletions nodes are deleted.
        Return the number of nodes deleted.
        """
        deleted = 0
        current = self.head
        while current is not None:
            if max_deletions is not None and deleted >= max_deletions:
                break
            following = current.next  # remember before unlinking!
            if current.data == data:
                self._unlink(current)
                deleted += 1
            current = following
        return deleted

    def _unlink(self, node):
        """Helper: remove the given node from the list (start, middle or end)."""
        if node.prev is None:  # node is the head
            self.head = node.next
        else:
            node.prev.next = node.next

        if node.next is not None:  # node is not the last one
            node.next.prev = node.prev

        node.next = None  # detach the deleted node
        node.prev = None


def check_backward_links(dll):
    """Sanity check: every node's prev must point to the node before it."""
    previous = None
    current = dll.head
    while current is not None:
        if current.prev is not previous:
            return False
        previous = current
        current = current.next
    return True


if __name__ == '__main__':
    print('===== Task 1: length_list =====')
    list1 = DoublyLinkedList()
    print(list1, '| length:', list1.length_list())          # empty list | 0
    list1.add_to_tail(NodeDouble(10))
    print(list1, '| length:', list1.length_list())          # 10 | 1
    for value in (20, 30, 40, 50):
        list1.add_to_tail(NodeDouble(value))
    print(list1, '| length:', list1.length_list())          # 10 <-> ... <-> 50 | 5

    print('\n===== Task 2: print_backwards =====')
    list1.print_backwards()                                  # 50 <-> 40 <-> 30 <-> 20 <-> 10
    DoublyLinkedList().print_backwards()                     # empty list
    single = DoublyLinkedList()
    single.add_to_tail(NodeDouble(99))
    single.print_backwards()                                 # 99

    print('\n===== Task 3: insert_at_position =====')
    list2 = DoublyLinkedList()
    print(list2.insert_at_position(NodeDouble(50), 2), list2)   # False empty list  (invalid)
    print(list2.insert_at_position(NodeDouble(50), -1), list2)  # False empty list  (negative)
    print(list2.insert_at_position(NodeDouble(50), 0), list2)   # True 50           (empty, start)
    print(list2.insert_at_position(NodeDouble(10), 0), list2)   # True 10 <-> 50    (start)
    print(list2.insert_at_position(NodeDouble(30), 1), list2)   # True 10 <-> 30 <-> 50  (middle)
    print(list2.insert_at_position(NodeDouble(70), 3), list2)   # True 10 <-> 30 <-> 50 <-> 70  (end)
    print(list2.insert_at_position(NodeDouble(300), 10), list2) # False (not available)
    print('backwards: ', end='')
    list2.print_backwards()                                  # 70 <-> 50 <-> 30 <-> 10
    print('prev links ok:', check_backward_links(list2))     # True

    print('\n===== Optional 1: delete_by_position =====')
    print(list2.delete_by_position(10), list2)               # False (invalid)
    print(list2.delete_by_position(-1), list2)               # False (negative)
    print(list2.delete_by_position(1), list2)                # True 10 <-> 50 <-> 70 (middle)
    print(list2.delete_by_position(0), list2)                # True 50 <-> 70        (start)
    print(list2.delete_by_position(1), list2)                # True 50               (end)
    print(list2.delete_by_position(0), list2)                # True empty list       (last node)
    print(list2.delete_by_position(0), list2)                # False empty list
    print('prev links ok:', check_backward_links(list2))     # True

    print('\n===== Optional 2: delete_by_data with max_deletions =====')
    list3 = DoublyLinkedList()
    for value in (5, 1, 5, 2, 5, 3, 5):
        list3.add_to_tail(NodeDouble(value))
    print(list3)                                             # 5 <-> 1 <-> 5 <-> 2 <-> 5 <-> 3 <-> 5
    print(list3.delete_by_data(5, 2), list3)                 # 2  1 <-> 2 <-> 5 <-> 3 <-> 5
    print(list3.delete_by_data(42), list3)                   # 0  (not found)
    print(list3.delete_by_data(5, 0), list3)                 # 0  (max 0 -> nothing deleted)
    print(list3.delete_by_data(5), list3)                    # 2  1 <-> 2 <-> 3  (delete all)
    print('backwards: ', end='')
    list3.print_backwards()                                  # 3 <-> 2 <-> 1
    print('prev links ok:', check_backward_links(list3))     # True

    list4 = DoublyLinkedList()
    for value in (7, 7, 7):
        list4.add_to_tail(NodeDouble(value))
    print(list4.delete_by_data(7), list4)                    # 3 empty list (all nodes)
    print(list4.delete_by_data(7), list4)                    # 0 empty list
