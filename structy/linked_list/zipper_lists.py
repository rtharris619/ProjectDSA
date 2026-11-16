# Write a function, zipper_lists, that takes in the head of two linked lists as arguments. 
# The function should zipper the two lists together into single linked list by alternating nodes.
# If one of the linked lists is longer than the other, the resulting list should terminate with the remaining nodes.
# The function should return the head of the zippered linked list.

# Do this in-place, by mutating the original Nodes.

# You may assume that both input lists are non-empty.


from structy.helpers.linked_list_helper import LinkedListNode as Node


def zipper_lists(head_1, head_2):
    tail = head_1 # last node in our merged list (a)
    current_1 = head_1.next # next available node from list 1 (b)
    current_2 = head_2 # next available node from list 2 (x)
    count = 0
    while current_1 and current_2:
        if count % 2 == 0:
            tail.next = current_2 # modifies the linked list (a -> x)
            current_2 = current_2.next # only moves the current_2 variable (x -> y)
        else:
            tail.next = current_1 # modifies the linked list (x -> b)
            current_1 = current_1.next # only moves the current_1 variable (b -> c)
        tail = tail.next # only moves the tail variable (a -> x)
        count += 1
    if current_1:
        tail.next = current_1 # modifies the linked list
    if current_2:
        tail.next = current_2 # modifies the linked list
    return head_1


def zipper_lists_rec(head_1: Node, head_2: Node) -> Node:
    if head_1 is None and head_2 is None:
        return None
    if head_1 is None:
        return head_2
    if head_2 is None:
        return head_1

    next_1 = head_1.next
    next_2 = head_2.next
    head_1.next = head_2
    head_2.next = zipper_lists_rec(next_1, next_2)
    return head_1


def traversal(head: Node):
    if head is None:
        print()
        return
    print(head.val, end=" ")
    traversal(head.next)


def driver():
    a = Node("a")
    b = Node("b")
    c = Node("c")
    d = Node("d")
    e = Node("e")
    f = Node("f")
    a.next = b
    b.next = c
    c.next = d
    d.next = e
    e.next = f
    # a -> b -> c -> d -> e -> f

    x = Node("x")
    y = Node("y")
    z = Node("z")
    x.next = y
    y.next = z
    # x -> y -> z

    res = zipper_lists_rec(a, x) # a -> x -> b -> y -> c -> z -> d -> e -> f
    traversal(res)
