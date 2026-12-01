# Write a function, all_tree_paths, that takes in the root of a binary tree.
# The function should return a 2-Dimensional list where each subarray represents a root-to-leaf path in the tree.

# The order within an individual path must start at the root and end at the leaf,
# but the relative order among paths in the outer list does not matter.

# You may assume that the input tree is non-empty.


from structy.helpers.binary_tree_helper import BinaryTree, BinaryTreeNode as Node
from math import inf
from collections import deque


def all_tree_paths(root):
    results = _all_tree_paths(root)
    for lst in results:
        lst.reverse()
    return results


def _all_tree_paths(root):
    if root is None:
        return []
    if root.left is None and root.right is None:
        return [[ root.val ]]

    all_paths = []
    left_paths = _all_tree_paths(root.left)
    for path in left_paths:
        path.append(root.val)
        all_paths.append(path)
    right_paths = _all_tree_paths(root.right)
    for path in right_paths:
        path.append(root.val)
        all_paths.append(path)
    return all_paths


def driver():
    a = Node('a')
    b = Node('b')
    c = Node('c')
    d = Node('d')
    e = Node('e')
    f = Node('f')

    a.left = b
    a.right = c
    b.left = d
    b.right = e
    c.right = f

    #      a
    #    /   \
    #   b     c
    #  / \     \
    # d   e     f

    res = all_tree_paths(a) # ->
    # [ 
    #   [ 'a', 'b', 'd' ], 
    #   [ 'a', 'b', 'e' ], 
    #   [ 'a', 'c', 'f' ] 
    # ] 
    print(res)
