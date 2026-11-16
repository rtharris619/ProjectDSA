# Write a function sumOfLengths that takes in a list of strings and returns the total length of the strings.
# You must solve this recursively.


def sum_of_lengths(strings: list[str]) -> int:
    if len(strings) == 0:
        return 0
    return len(strings[0]) + sum_of_lengths(strings[1:])


def sum_of_lengths_2(strings, i = 0):
    if i == len(strings):
        return 0
    return len(strings[i]) + sum_of_lengths_2(strings, i + 1)



def driver():
    res = sum_of_lengths(['bike', 'at', 'pencils', 'phone']) # -> 18
    print(res)
