# Write a function, reverse_string, that takes in a string as an argument.
# The function should return the string with its characters in reverse order.
# You must do this recursively.


def reverse_string(s: str) -> str:
    if len(s) == 0:
        return ""
    return reverse_string(s[1:]) + s[0]


def driver():
    res = reverse_string("stopwatch") # -> "hctawpots"
    print(res)