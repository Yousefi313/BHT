# Singly Linked List in Python

This README explains [`singly_linked_list.py`](singly_linked_list.py), a small singly linked list written from scratch in Python.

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
5. [The demo at the bottom of the file](#the-demo-at-the-bottom-of-the-file)
6. [Time complexity](#time-complexity)
7. [Common pitfalls](#common-pitfalls)

---

## What is a singly linked list?

A **linked list** stores a sequence of values. A Python `list` keeps its values side by side in one block of memory. A linked list instead stores each value in its own small object called a **node**. Each node holds:

- **`data`**: the value itself.
- **`next`**: a reference (pointer) to the next node in the sequence.

The list only needs to remember the **first** node, called the **head**. You reach every other node by following the `next` references one after another. The last node's `next` is `None`, which marks the end of the list.

It is called **singly** linked because each node points only *forward*. A *doubly* linked list also has a `prev` pointer that points backward.

```
 head
  │
  ▼
┌────┬───┐    ┌────┬───┐    ┌────┬───┐
│  5 │ ●─┼──► │ 10 │ ●─┼──► │ 15 │ ●─┼──► None
└────┴───┘    └────┴───┘    └────┴───┘
 data next     data next     data next
```

**Pros compared with a Python list:**
- Inserting or removing at the front is O(1). You only change the head, and no other elements need to shift.
- Once you hold a reference to a node, you can insert after it in O(1).

**Cons:**
- There is no indexing: `my_list[3]` doesn't exist. To reach position *k* you must walk *k* steps from the head, which is O(n).
- Each node uses extra memory for its `next` reference.

---

## Running the code

```bash
python3 singly_linked_list.py
```

Output:

```
5 --> 10 --> 15 --> 20 --> 25 --> 30
```

---

## The `Node` class

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
```

A `Node` is one element of the list.

| Attribute | Meaning |
|-----------|---------|
| `data`    | The value stored in this node. It can be any Python object (int, str, …). |
| `next`    | The node that comes after this one. It starts as `None` because a new node is not yet connected to anything. |

Example:

```python
n = Node(5)
print(n.data)  # 5
print(n.next)  # None
```

> **Important:** the list methods `add_to_tail` and `insert_at_position` expect a **`Node` object**, not a raw value.
> Write `add_to_tail(Node(5))`, not `add_to_tail(5)`. A plain `int` has no `.next` attribute, so the second call would crash with
> `AttributeError: 'int' object has no attribute 'next'`.

---

## The `SinglyLinkedList` class

### `__init__`

```python
def __init__(self):
    self.head = None
```

A new list is empty, so `head` is `None`. **The whole list is reachable only through `head`.** If you lose the reference to the head, you lose the list.

---

### `__repr__`

```python
def __repr__(self):
    return_tokens = []
    current = self.head
    while current is not None:
        return_tokens.append(str(current.data))
        current = current.next

    if return_tokens:
        return_str = ' --> '.join(return_tokens)
    else:
        return_str = 'empty list'
    return return_str
```

`__repr__` is the special method Python calls to get a text representation of an object. `print(my_list)` and typing `my_list` in the interactive shell both use it. (`print` normally calls `__str__`, but falls back to `__repr__` when `__str__` is not defined.)

**How it works, step by step:**

1. Create an empty Python list `return_tokens` to collect the values as strings.
2. Start at the head: `current = self.head`.
3. **Traverse** the list. While `current` is not `None`:
   - add `str(current.data)` to `return_tokens`,
   - move forward: `current = current.next`.
4. When `current` becomes `None`, we have passed the last node.
5. If any values were collected, join them with `' --> '`. Otherwise the list is empty, so return `'empty list'`.

This loop is the **standard traversal pattern** for linked lists. Every other method uses some variation of it:

```python
current = self.head
while current is not None:
    # ... do something with current ...
    current = current.next
```

---

### `add_to_tail(node)`

```python
def add_to_tail(self, node):
    if self.head is None:
        self.head = node
    else:
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node
```

Appends `node` to the **end** of the list.

**Case 1: the list is empty** (`self.head is None`).
The new node simply becomes the head.

```
before:  head → None
after:   head → [5] → None
```

**Case 2: the list already has nodes.**
We have to find the **last** node, the one whose `next` is `None`. Note the loop condition is `current.next is not None`, *not* `current is not None`. We want to **stop on** the last node, not walk past it. If we walked past it, `current` would be `None` and we couldn't attach anything.

Then we connect the new node: `current.next = node`.

```
before:  head → [5] → [10] → None
                       ▲
                    current (last node)

after:   head → [5] → [10] → [15] → None
```

---

### `delete_by_data(data)`

```python
def delete_by_data(self, data):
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
```

Removes the **first** node whose `data` equals `data`. Returns `True` if a node was removed, `False` if the value wasn't in the list.

To remove a node from a singly linked list, you must change the `next` of the node **before** it, so the previous node "skips over" the removed one. A node doesn't know its predecessor, so we track it ourselves in `previous` while we walk.

**Case 1: the head matches.**
There is no previous node, so instead we move the head forward one step:

```
before:  head → [5] → [10] → [15] → None        delete_by_data(5)

after:   head → [10] → [15] → None
         [5] → None   (detached, will be garbage-collected)
```

`current.next = None` disconnects the removed node from the list. This isn't strictly required, but it is tidy and avoids an orphaned node that still points into the list.

**Case 2: a node further along matches.**
The loop walks with two pointers, `previous` and `current`. When `current` matches:

```
before:  head → [5] → [10] → [15] → None        delete_by_data(10)
                 ▲      ▲
             previous current

previous.next = current.next   →   [5] now points to [15]
current.next  = None           →   [10] is detached

after:   head → [5] → [15] → None
```

**Why "order important!!"?**
In the `else` branch, `previous = current` must happen **before** `current = current.next`. If you swapped them, `previous` would end up equal to the new `current` and you would lose the real predecessor.

**Case 3: no match.**
The loop runs until `current` is `None`, `found` stays `False`, and the method returns `False`. An empty list also lands here, because `current` is `None` from the start.

---

### `insert_at_position(node, pos)`

```python
def insert_at_position(self, node, pos):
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

    while current_pos < pos and current is not None:
        previous = current  # order important!!
        current = current.next
        current_pos += 1

    if current_pos == pos:  # found the position
        previous.next = node
        node.next = current
        success = True

    return success
```

Inserts `node` so that it ends up at index `pos`, counting from **0** like a Python list. Returns `True` on success, or `False` if the position is invalid.

Valid positions are `0` up to and including `length`. Position `length` means "append at the end".

**Case 1: negative position.** This is invalid, so the method returns `False` right away.

**Case 2: `pos == 0`, insert at the head.**
The new node points to the old head, then becomes the new head. The **order matters**: if you set `self.head = node` first, you lose the reference to the old head. This case also works on an empty list, because `node.next` simply becomes `None`.

```
before:  head → [5] → [10] → None          insert_at_position(Node(1), 0)

after:   head → [1] → [5] → [10] → None
```

**Case 3: `pos > 0`.**
Walk forward `pos` steps, keeping `previous` one node behind `current`. After the loop:

- `previous` is the node at index `pos - 1`, the one that will point to the new node.
- `current` is the node currently at index `pos`. The new node will point to it. It may be `None` if we are inserting at the end.

Then the new node is linked in between them:

```
before:  head → [5] → [10] → [15] → None       insert_at_position(Node(7), 1)
                 ▲      ▲
             previous current

previous.next = node      →  [5] → [7]
node.next     = current   →  [7] → [10]

after:   head → [5] → [7] → [10] → [15] → None
```

**Inserting at the end** works the same way. With 3 nodes and `pos = 3`, the loop walks off the last node: `previous` is the last node and `current` is `None`. The new node is attached after the last node and its `next` is `None`.

**Position too large.** If `pos > length`, the loop stops early because `current` becomes `None` before `current_pos` reaches `pos`. Then `current_pos != pos`, so nothing is changed and the method returns `False`.

**Why the loop checks `current is not None` (not `current.next is not None`).**
Checking `current.next` would stop *on* the last node and make it impossible to insert at the end. It would also crash on an empty list, because `None.next` is an error.

---

## The demo at the bottom of the file

```python
my_singly_linked_list = SinglyLinkedList()
my_singly_linked_list.add_to_tail(Node(5))
my_singly_linked_list.add_to_tail(Node(10))
my_singly_linked_list.add_to_tail(Node(15))
my_singly_linked_list.add_to_tail(Node(20))
my_singly_linked_list.add_to_tail(Node(25))
my_singly_linked_list.add_to_tail(Node(30))
print(my_singly_linked_list)
```

This builds the list `5 → 10 → 15 → 20 → 25 → 30` and prints it with `__repr__`.

A longer example that uses every method:

```python
lst = SinglyLinkedList()
print(lst)                              # empty list

lst.add_to_tail(Node(5))
lst.add_to_tail(Node(10))
lst.add_to_tail(Node(15))
print(lst)                              # 5 --> 10 --> 15

lst.insert_at_position(Node(1), 0)      # True  (new head)
lst.insert_at_position(Node(7), 2)      # True  (middle)
lst.insert_at_position(Node(99), 5)     # True  (end)
lst.insert_at_position(Node(0), 42)     # False (too far)
print(lst)                              # 1 --> 5 --> 7 --> 10 --> 15 --> 99

lst.delete_by_data(1)                   # True  (head)
lst.delete_by_data(10)                  # True  (middle)
lst.delete_by_data(123)                 # False (not present)
print(lst)                              # 5 --> 7 --> 15 --> 99
```

> Note: the demo code runs at module level. If you `import singly_linked_list` from another file, the demo also runs and prints. To avoid that, wrap it in
> `if __name__ == "__main__":`.

---

## Time complexity

*n* = number of nodes in the list.

| Operation | Time | Why |
|-----------|------|-----|
| `__repr__` | O(n) | Visits every node once. |
| `add_to_tail` | O(n) | Must walk to the last node. Keeping a `tail` reference would make this O(1). |
| `delete_by_data` | O(n) | In the worst case the value is at the end or missing. Deleting the head is O(1). |
| `insert_at_position` | O(pos) | Walks `pos` steps. Inserting at position 0 is O(1). |

All operations use O(1) extra memory, except `__repr__`, which builds a list of n strings.

---

## Common pitfalls

1. **Passing raw values instead of `Node` objects.** Write `add_to_tail(Node(5))`, not `add_to_tail(5)`.
2. **Losing the head.** When inserting at the front, set `node.next = self.head` *before* `self.head = node`.
3. **Updating pointers in the wrong order while walking.** Always set `previous = current` before `current = current.next`.
4. **Choosing the wrong loop condition.**
   - `while current is not None` visits every node, and `current` ends as `None`.
   - `while current.next is not None` stops **on** the last node. Use it only when you need the last node and you already know the list is not empty.
5. **Forgetting edge cases.** Always think about the empty list, the head, and the tail.
