# Sean Scott 6/7/67
# insertion_sort.py

import random
values = [random.randint(1, 100) for yes in range(10)]
print(values)


def insertion_sort(numbers):
    for i in range(1, len(values)):
        j = i - 1
        temp = values[i]
        # saying if temp value is less that the 'no' iteration
        while j >= 0 and temp < values[j]:
            values[j + 1] = values[j]
            j -= 1
        values[j + 1] = temp
    return numbers

insertion_sort(values)


print(values)



