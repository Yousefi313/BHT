# Singly Linked List

This README explains [`singly_linked_list.py`](singly_linked_list.py), the singly linked list from **DataEng PR2, lecture 1: Linked lists**. The code includes the group-programming task, extended so that `insert_at_position()` works at the start, in the middle and at the end of the list, and then corrected.

## Contents

1. [What is a singly linked list?](#what-is-a-singly-linked-list)
2. [Running the code](#running-the-code)
3. [The `Node` class](#the-node-class)
4. [The `SinglyLinkedList` class](#the-singlylinkedlist-class)
   - [`__init__`](#__init__)
   - [`__repr__`](#__repr__)
   - [`add_to_tail`](#add_to_tailnode)
   - [`delete_by_data`](#delete_by_datadata)
   - [`insert_at_position`](#insert_at_positionnode-pos)
5. [Time complexity](#time-complexity)
6. [What was corrected](#what-was-corrected)
7. [Common pitfalls](#common-pitfalls)

---

## What is a singly linked list?

From the lecture:

- Each node contains **data** and a **pointer to the next node**.
- A **head** pointer points to the first node.
- The last node is the **tail node**. There is **no** pointer pointing to the tail node.
- The tail node has no pointer to a next node: its `next` is `None`.

In our Python code, a "pointer" is simply an **attribute of a node instance** that refers to another node object.

```
 head
  │
  ▼
┌────┬───┐    ┌────┬───┐    ┌────┬───┐
│  5 │ ●─┼──► │ 10 │ ●─┼──► │ 15 │ ●─┼──► None
└────┴───┘    └────┴───┘    └────┴───┘
 data next     data next     data next    (tail)
```

You can only reach a node by starting at `head` and following `next` pointers. For example, `head.next.next.data` is `15`.

**Compared with a Python `list`:**

| | Python `list` | Singly linked list |
|---|---|---|
| Access by index (`lst[3]`) | O(1) | O(n): walk from the head |
| Insert/delete at the front | O(n): the other elements shift | O(1) |
| Memory | Values side by side | Each node also stores a `next` reference |

---

## Running the code

```bash
python3 singly_linked_list.py
```

This runs the lecture's test cases, which sit under `if __name__ == '__main__':`. Because of that guard, importing the module from another file does **not** run the tests:

```python
from singly_linked_list import Node, SinglyLinkedList
```

---

## The `Node` class

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
```

| Attribute | Meaning |
|---|---|
| `data` | The value stored in the node. It can be any object (`5`, `'a'`, …). |
| `next` | The following node. It starts as `None` because a new node is not linked to anything yet. |

> The list methods take **`Node` objects**, not raw values. Write `add_to_tail(Node(5))`, not `add_to_tail(5)`. A plain `int` has no `.next` attribute, so the second call would crash.

---

## The `SinglyLinkedList` class

### `__init__`

```python
def __init__(self):
    self.head = None
```

A new list is empty. The list object only stores the `head`. **Everything else is reachable only through it.**

> **Side note from the lecture:** `SinglyLinkedList()` (with brackets) creates an *instance*. `SinglyLinkedList` (without brackets) is the *class itself*. Assigning `SinglyLinkedList.head = ...` would create a **class variable** that every instance shares, which is almost never what you want.

---

### `__repr__`

```python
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
```

`__repr__` returns the text Python shows for the object, both in `print(my_list)` and when you type `my_list` in Jupyter or the REPL.

It uses the **standard traversal pattern** that every method builds on:

```python
current = self.head
while current is not None:
    # ... do something with current ...
    current = current.next
```

The values are collected as strings and joined with `' --> '`. An empty list prints as `empty list`.

---

### `add_to_tail(node)`

```python
def add_to_tail(self, node):
    if self.head is None:
        self.head = node
    else:
        current = self.head
        while current.next is not None:  # stop ON the last node
            current = current.next
        current.next = node
```

- **Empty list:** the node becomes the head.
- **Otherwise:** walk to the **last** node and attach the new node to it.

The loop condition is `current.next is not None`, not `current is not None`. We need to **stop on** the tail so we can set its `next`. If we walked past it, `current` would be `None` and we couldn't attach anything.

```
before:  head → [5] → [10] → None
                       ▲ current (tail)
after:   head → [5] → [10] → [15] → None
```

---

### `delete_by_data(data)`

Deletes the **first** node whose `data` equals `data`. Returns `True` if a node was deleted, otherwise `False`.

To remove a node, the node **before** it must skip over it. A node doesn't know its predecessor, so we track it in a variable `previous` while walking.

**Start of the list: the head matches.** There is no previous node, so the head moves forward:

```python
if current is not None and current.data == data:
    self.head = current.next
    current.next = None  # detach the deleted node
    found = True
```

```
before:  head → [20] → [50] → [70] → None      delete_by_data(20)
after:   head → [50] → [70] → None
```

**Middle or end.** Walk with two pointers. When `current` matches, re-link `previous` past it:

```python
while not found and current is not None:
    if current.data == data:
        previous.next = current.next
        current.next = None  # detach the deleted node
        found = True
    else:
        previous = current  # order important!!
        current = current.next
```

```
before:  head → [20] → [50] → [70] → None      delete_by_data(50)
                 ▲      ▲
             previous current
after:   head → [20] → [70] → None
```

At the end of the list, `current.next` is `None`, so `previous.next = None` makes `previous` the new tail. The same code covers both the middle and the end.

**Why "order important!!"?** `previous = current` must run **before** `current = current.next`. If you swapped them, both variables would point to the same node and you would lose the predecessor.

**Not found or empty list:** the loop ends with `current is None`, and the method returns `False`.

---

### `insert_at_position(node, pos)`

Inserts `node` so that it ends up at index `pos`, counting from **0**. Valid positions are `0` up to and including `length`, where `pos == length` means "append at the end". The method returns `True` on success, or `False` for an invalid position, and then the list is unchanged.

```python
def insert_at_position(self, node, pos):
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

    while current_pos < pos and current is not None:
        previous = current  # order important!!
        current = current.next
        current_pos += 1

    if current_pos == pos:  # found the position
        previous.next = node  # order important!!
        node.next = current
        success = True

    return success
```

**Start (`pos == 0`).** The new node points to the old head, then becomes the head. The order matters: if you set `self.head = node` first, you lose the old head and the rest of the list. This also works on an empty list, because `node.next` simply becomes `None`.

```
before:  head → [50] → None            insert_at_position(Node(10), 0)
after:   head → [10] → [50] → None
```

**Middle.** Walk `pos` steps. Afterwards, `previous` is the node at index `pos - 1` and `current` is the node at index `pos`. The new node goes between them:

```
before:  head → [10] → [50] → None     insert_at_position(Node(30), 1)
                 ▲      ▲
             previous current
previous.next = node  →  [10] → [30]
node.next = current   →  [30] → [50]
after:   head → [10] → [30] → [50] → None
```

**End (`pos == length`).** The loop steps past the tail, so `current` becomes `None` exactly when `current_pos` reaches `pos`. `previous` is the tail, and the new node's `next` becomes `None`. This is the same code as the middle case, with no extra branch.

```
before:  head → [10] → [30] → [50] → None          insert_at_position(Node(70), 3)
after:   head → [10] → [30] → [50] → [70] → None
```

**Invalid position (`pos < 0` or `pos > length`).** For `pos > length`, the loop stops early because `current` becomes `None` while `current_pos < pos`. Then `current_pos != pos`, so nothing changes and the method returns `False`.

**Lecture test cases** (all reproduced by `python3 singly_linked_list.py`):

| Call | Result | List afterwards |
|---|---|---|
| `insert_at_position(Node(50), 2)` on an empty list | `False` | `empty list` |
| `insert_at_position(Node(50), 0)` | `True` | `50` |
| `insert_at_position(Node(10), 0)` | `True` | `10 --> 50` |
| `insert_at_position(Node(30), 1)` | `True` | `10 --> 30 --> 50` |
| `insert_at_position(Node(70), 3)` | `True` | `10 --> 30 --> 50 --> 70` |
| `insert_at_position(Node(300), 5)` | `False` | unchanged |

---

## Time complexity

*n* = number of nodes.

| Operation | Time | Notes |
|---|---|---|
| `__repr__` | O(n) | Visits every node. |
| `add_to_tail` | O(n) | There is no tail pointer, so it must walk to the end. |
| `delete_by_data` | O(n) | O(1) if the head matches. |
| `insert_at_position` | O(pos) | O(1) at position 0. |

---

## What was corrected

Compared with the group-programming version:

1. **`insert_at_position` is simpler and no longer crashes.** The lecture solution's loop stops *on* the last node (`current.next != None`) and needs an extra `elif current_pos + 1 == pos` branch for the end. That branch crashes for `insert_at_position(node, 1)` on an **empty** list: `current` is `None`, so `previous = current` followed by `previous.next = node` raises `AttributeError: 'NoneType' object has no attribute 'next'`. Here, the loop condition `current is not None` lets the loop step *past* the tail, so the middle and end cases share the same two lines of code. On an empty list, position 1 correctly returns `False`. Negative positions are rejected explicitly with `if pos < 0`.
2. **`delete_by_data` detaches a deleted head.** The deleted head's `next` is set to `None`, consistent with the middle and end cases.
3. **The demo or tests only run when the file is executed directly** (`if __name__ == '__main__':`), not when it is imported.
4. **`is None` / `is not None` replace `== None` / `!= None`.** This is the recommended Python style (PEP 8): it checks identity, and a class can't override it.

All cases were tested on lists of length 0–5: every insert position from −1 to length + 2, and every delete value, including values that aren't present.

---

## Common pitfalls

1. **Passing raw values instead of nodes.** Write `add_to_tail(Node(5))`.
2. **Losing the head.** At the start, set `node.next = self.head` *before* `self.head = node`.
3. **Swapping the walk order.** Always set `previous = current` before `current = current.next`.
4. **Choosing the wrong loop condition.**
   - `while current is not None` visits every node and ends with `current` set to `None`.
   - `while current.next is not None` stops **on** the last node. It crashes on an empty list unless you check for that first.
5. **Forgetting edge cases.** Always test the empty list, a one-node list, the start, the middle and the end.
