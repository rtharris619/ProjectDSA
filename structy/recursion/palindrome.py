# Write a function, palindrome, that takes in a string and returns a boolean
# indicating whether or not the string is the same forwards and backwards.

# You must solve this recursively.


def palindrome(s: str) -> bool:
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return palindrome(s[1:-1])


def palindrome_2(s):
    return _palindrome_2(s, 0, len(s) - 1)


def _palindrome_2(s, i, j):
    if i == len(s):
        return True
    if s[i] != s[j]:
        return False
    else:
        return _palindrome_2(s, i + 1, j - 1)


def driver():
    res = palindrome("rotator") # -> True
    print(res)

    res = palindrome("abcbca") # -> False
    print(res)