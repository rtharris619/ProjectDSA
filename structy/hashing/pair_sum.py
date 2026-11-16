# Write a function, pair_sum, that takes in a list and a target sum as arguments.
# The function should return a tuple containing a pair of indices whose elements sum to the given target.
# The indices returned must be unique.

# Be sure to return the indices, not the elements themselves.

# There is guaranteed to be one such pair that sums to the target.


def pair_sum(numbers: list[int], target_sum: int) -> tuple[int, int]:
    prev: dict[int, int] = {}
    for i, num in enumerate(numbers):
        complement = target_sum - num
        if complement in prev:
            return (prev[complement], i)
        prev[num] = i


def driver():
    numbers = [3, 2, 5, 4, 1]
    target = 8
    res = pair_sum(numbers, target)
    print(res)
