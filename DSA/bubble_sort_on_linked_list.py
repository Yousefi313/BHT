# Implementing bubble sort on linked list
import random
import sys
from pathlib import Path

# LinkedList/singly_linked_list is not a package, so I added its folder to the import path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "LinkedList" / "singly_linked_list"))

from singly_linked_list import Node, SinglyLinkedList


def get_length(linked_list):
    """Count the nodes by walking from head to the end."""
    count = 0
    current = linked_list.head
    while current is not None:
        count += 1
        current = current.next
    return count


def bubble_sort(linked_list):
    """Sort the linked list in ascending order.
    Swaps the data of neighbouring nodes, the nodes themselves stay in place."""
    size = get_length(linked_list)

    for i in range(size - 1):
        swapped = False
        current = linked_list.head
        for j in range(size - i - 1):          # same limits as the list version
            if current.data > current.next.data:
                current.data, current.next.data = current.next.data, current.data
                swapped = True
            current = current.next             # move to the next pair (j, j+1)
        if not swapped:                        # no swaps -> already sorted
            break


if __name__ == '__main__':
    numbers = random.sample(range(1, 101), 10)   # unique numbers in random order

    linked_list = SinglyLinkedList()
    for number in numbers:
        linked_list.add_to_tail(Node(number))

    print(f"Before sorting: {linked_list}")
    bubble_sort(linked_list)
    print(f"After sorting:  {linked_list}")
