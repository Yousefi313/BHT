# Doubly Linked List

This README explains [`doubly_linked_list.py`](doubly_linked_list.py), the doubly linked list from **DataEng PR2, lecture 1: Linked lists**. The code includes the group-programming task, extended so that `delete_by_data()` works at the start, in the middle and at the end of the list, and then corrected.

It builds on the [singly linked list](../singly_linked_list/README.md), so read that one first.

## Contents

1. [What is a doubly linked list?](#what-is-a-doubly-linked-list)
2. [Running the code](#running-the-code)
3. [The `NodeDouble` class](#the-nodedouble-class)
4. [The `DoublyLinkedList` class](#the-doublylinkedlist-class)
   - [`__init__`](#__init__)
   - [`__repr__`](#__repr__)
   - [`add_to_tail`](#add_to_tailnode)
   - [`delete_by_data`](#delete_by_datadata)
5. [Checking the backward links](#checking-the-backward-links)
6. [Time complexity](#time-complexity)
7. [What was corrected](#what-was-corrected)
8. [Common pitfalls](#common-pitfalls)

---

## What is a doubly linked list?

From the lecture:

- Each node contains **data** and **two pointers**: one to the **previous** node and one to the **next** node.
- A **head** pointer points to the first node.
- The last node is the **tail node**. There is **no** pointer pointing to the tail node.
- The head node has no pointer to a previous node: its `previous` is `None`.
- The tail node has no pointer to a next node: its `next` is `None`.

```
          head
           │
           ▼
None ◄── [10] ⇄ [20] ⇄ [30] ──► None
```

Each node:

```
┌──────────┬──────┬──────┐
│ previous │ data │ next │
└──────────┴──────┴──────┘
```

**The main rule:** for two neighbouring nodes `A` and `B`, `A.next is B` must be true **exactly when** `B.previous is A` is true. Every method that changes the list must update **both directions**.

| | Singly | Doubly |
|---|---|---|
| Pointers per node | `next` | `previous` and `next` |
| Walk backward | Not possible | Possible |
| Delete a node you already hold | Needs its predecessor, which takes an O(n) search | O(1) via `node.previous` |
| Memory per node | Less | One extra reference |
| Work per insert or delete | Update one link | Update two links |

---

## Running the code

```bash
python3 doubly_linked_list.py
```

This runs the lecture's test cases, which sit under `if __name__ == '__main__':`. Importing the module does not run them:

```python
from doubly_linked_list import NodeDouble, DoublyLinkedList
```

---

## The `NodeDouble` class

```python
class NodeDouble:
    def __init__(self, data):
        self.data = data
        self.previous = None
        self.next = None
```

| Attribute | Meaning |
|---|---|
| `data` | The stored value. |
| `previous` | The node before this one, or `None` for the head. |
| `next` | The node after this one, or `None` for the tail. |

**Why not reuse `Node` from the singly list?** That `Node` has no `previous` attribute. Python creates the attribute the first time you assign it, so `add_to_tail` mostly works anyway. But a node added to an **empty** list becomes the head without that assignment, so `head.previous` raises `AttributeError`. `NodeDouble` sets `previous = None` from the start, so every node always has both pointers.

---

## The `DoublyLinkedList` class

### `__init__`

```python
def __init__(self):
    self.head = None
```

The same as the singly list: an empty list has no head, and there is no tail pointer.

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
        return_str = ' <--> '.join(return_tokens)
    else:
        return_str = 'empty list'
    return return_str
```

This is identical to the singly version except for the separator, `' <--> '`, which shows that links go both ways:

```
10 <--> 20 <--> 30
```

⚠️ `__repr__` walks **forward only**, using `next`. A broken `previous` link never shows up in the printed output. See [Checking the backward links](#checking-the-backward-links).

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
        node.previous = current  # link in both directions
        current.next = node
```

- **Empty list:** the node becomes the head. Its `previous` is already `None`.
- **Otherwise:** walk to the tail, then link the nodes **in both directions**:
  - `node.previous = current`: the new node points back to the old tail.
  - `current.next = node`: the old tail points forward to the new node.

```
before:  None ◄─ [10] ⇄ [20] ─► None
                         ▲ current (tail)
after:   None ◄─ [10] ⇄ [20] ⇄ [30] ─► None
```

The lecture example `head.next.next.previous.data` returns the data of the **second** node. Going forward twice and back once lands on index 1, which shows that the backward links are set.

---

### `delete_by_data(data)`

Deletes the **first** node whose `data` equals `data`. Returns `True` if a node was deleted, otherwise `False`.

There are three situations. Each one needs different pointer updates.

#### 1. Start: the head matches

```python
if self.head is not None and self.head.data == data:
    new_head = self.head.next  # order important!!
    self.head.next = None
    self.head.previous = None
    if new_head is not None:  # prior to deletion, list has at least 2 nodes
        new_head.previous = None  # the new head has no previous node
    self.head = new_head  # None if the list is now empty
    found = True
```

1. **Save** the second node in `new_head` *before* cutting any links. Otherwise the rest of the list is lost.
2. **Detach** the old head: set both of its pointers to `None`.
3. **Fix the backward link** of the new head. It is now the head, so its `previous` must be `None`. Without this line, the new head still points back to the deleted node.
4. **Move** the head forward. If there was only one node, `new_head` is `None` and the list becomes empty.

```
before:  None ◄─ [10] ⇄ [20] ⇄ [30] ─► None      delete_by_data(10)

after:   None ◄─ [20] ⇄ [30] ─► None
         [10]   (both pointers None, detached)
```

#### 2. and 3. Middle or end

```python
else:
    current_node = self.head
    previous_node = None  # previous_node is a node,
                          # some_node.previous is an attribute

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
```

The walk uses the same two-pointer pattern as the singly list. The code comment warns not to confuse the **variable** `previous_node` with the **attribute** `.previous`.

Because the head was handled in the `if` branch, a match found here is never the head, so `previous_node` is never `None` when it is used.

**End** (`current_node.next is None`): the second-to-last node becomes the new tail.

```
before:  [20] ⇄ [30] ⇄ [50] ⇄ [60] ─► None      delete_by_data(60)

previous_node.next = None       →  [50] is the new tail
current_node.previous = None    →  [60] is detached

after:   [20] ⇄ [30] ⇄ [50] ─► None
```

**Middle**: two re-links, **one per direction**, then detach the node:

```
before:  [20] ⇄ [30] ⇄ [40] ⇄ [50]      delete_by_data(40)
                  ▲      ▲
       previous_node  current_node

previous_node.next = current_node.next          →  [30] ─► [50]   (forward skip)
current_node.next.previous = previous_node      →  [30] ◄─ [50]   (backward skip)
current_node.previous = None
current_node.next = None                        →  [40] detached

after:   [20] ⇄ [30] ⇄ [50]
```

**Not found or empty list:** the loop ends when `current_node is None`, and the method returns `False`.

**Lecture test cases** (all reproduced by `python3 doubly_linked_list.py`):

| Call | Result | List afterwards |
|---|---|---|
| start: `10 <--> 20 <--> 30 <--> 40 <--> 50 <--> 60` | | |
| `delete_by_data(100)` | `False` | unchanged |
| `delete_by_data(10)` (start) | `True` | `20 <--> 30 <--> 40 <--> 50 <--> 60` |
| `delete_by_data(40)` (middle) | `True` | `20 <--> 30 <--> 50 <--> 60` |
| `delete_by_data(60)` (end) | `True` | `20 <--> 30 <--> 50` |
| `delete_by_data(20)`, then `delete_by_data(50)` | | `30` |
| `delete_by_data(100)` on 1 node | `False` | `30` |
| `delete_by_data(30)` on 1 node | `True` | `empty list` |
| `delete_by_data(100)` on an empty list | `False` | `empty list` |

---

## Checking the backward links

`__repr__` only shows the forward direction, so a missing `previous` update is invisible when you print the list. This helper walks to the tail and then **back** to the head:

```python
def backward(dll):
    node = dll.head
    if node is None:
        return []
    while node.next is not None:    # go to the tail
        node = node.next
    values = []
    while node is not None:         # walk back via previous
        values.append(node.data)
        node = node.previous
    return values
```

For a correct list, `backward(dll)` always equals the forward order reversed, and `dll.head.previous` is `None`:

```python
dll = DoublyLinkedList()
for v in (10, 20, 30):
    dll.add_to_tail(NodeDouble(v))
dll.delete_by_data(10)
print(dll)              # 20 <--> 30
print(backward(dll))    # [30, 20]
print(dll.head.previous)  # None
```

With the original group-programming code, the last two lines printed `[30, 20, 10]` and a reference to the deleted node, which is the bug described below.

---

## Time complexity

*n* = number of nodes.

| Operation | Time | Notes |
|---|---|---|
| `__repr__` | O(n) | Visits every node. |
| `add_to_tail` | O(n) | There is no tail pointer, so it walks to the end. |
| `delete_by_data` | O(n) | The search is O(n). Unlinking the node is O(1). |

---

## What was corrected

Compared with the group-programming version (`singly_linked_list_expanded.py`):

1. **Bug: deleting the head left a stale backward link.** After `delete_by_data()` on the head, the new head's `previous` still pointed to the deleted node, so walking backward still reached it. Added: `new_head.previous = None`.
2. **The node class has a `previous` attribute.** The expanded file used the singly `Node`, which only has `data` and `next`. It now uses the lecture's `NodeDouble`, which sets `previous = None`.
3. **Removed an unused variable.** `add_to_tail` assigned `previous = current` in its loop but never used it. This was a leftover from the singly version.
4. **Simplified the head case.** `if new_head is not None: self.head = new_head / else: self.head = None` is the same as `self.head = new_head`.
5. **Removed a misleading comment.** "this is the only change from SinglyLinkedList" was no longer true.
6. **Clearer file name.** The file is now `doubly_linked_list.py` instead of `singly_linked_list_expanded.py`.
7. **The tests only run when the file is executed directly**, and the code uses `is None` / `is not None` (PEP 8).

All deletions were tested on lists of length 0–5: every value, including values that aren't present. After each one, every node's `previous` was checked to point at its real predecessor, and the head's `previous` was checked to be `None`.

---

## Common pitfalls

1. **Updating only one direction.** Every link change needs a matching `next` change **and** `previous` change.
2. **Forgetting the new head's `previous`.** After deleting the head, the new head must have `previous = None`.
3. **Using a node class without `previous`.** Use `NodeDouble`, not the singly `Node`.
4. **Trusting `print()` alone.** `__repr__` only shows forward links. Check `previous` too, for example with `backward()`.
5. **Losing the rest of the list.** Save `self.head.next` *before* setting the old head's pointers to `None`.
