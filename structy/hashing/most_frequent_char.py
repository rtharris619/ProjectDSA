# Write a function, most_frequent_char, that takes in a string as an argument.
# The function should return the most frequent character of the string.
# If there are ties, return the character that appears earlier in the string.
# You can assume that the input string is non-empty.

from collections import Counter

def most_frequent_char(s) -> str:
    count = Counter(s)

    most_frequent = s[0]
    for char in s:
        if count[char] > count[most_frequent]:
            most_frequent = char

    return most_frequent

def driver():
  res = most_frequent_char('bookeeper') # -> 'e'
  print(res)

  res = most_frequent_char('potato') # -> 'o'
  print(res)