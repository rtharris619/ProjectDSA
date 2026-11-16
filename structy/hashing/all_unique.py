# Write a function, all_unique, that takes in a list.
# The function should return a boolean indicating whether or not the list contains unique items.


from typing import Any


def all_unique(items: list[Any]) -> bool:
    items_set = set(items)
    return len(items) == len(items_set)


def driver():
    items = ["red", "blue", "yellow", "green", "orange"]
    res = all_unique(items)
    print(res)
