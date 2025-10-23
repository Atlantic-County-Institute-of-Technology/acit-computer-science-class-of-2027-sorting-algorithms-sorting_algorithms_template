# Sean Scott 6/7/67
# insertion_sort.py

import random


def insertion_sort(numbers):
    for i in range(1, len(numbers)):
        j = i - 1
        temp = numbers[i]
        # saying if temp value is less that the 'no' iteration
        while j >= 0 and temp < numbers[j]:
            numbers[j + 1] = numbers[j]
            j -= 1
        numbers[j + 1] = temp
    return numbers



