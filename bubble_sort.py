# Sean Scott 6/7/67
# bubbleSort.py

import random

def bubble_sort(numbers):
    yes = 0
    counter = 0
    no = yes + 1
    for yes in range(len(numbers)):
        for no in range(len(numbers)):
            if numbers[yes] < numbers[no]:
                numbers[yes], numbers[no] = numbers[no], numbers[yes]
        counter += 1
    no += 1
    return numbers

