# Sean Scott 6/7/67
# bubbleSort.py

import random
yes = 0
numbers = [random.randint(1, 100) for yes in range(10)]
counter = 0
print(numbers)
no = yes + 1
for yes in range(len(numbers)):
    for no in range(len(numbers)):
        if numbers[yes] < numbers[no]:
            numbers[yes], numbers[no] = numbers[no], numbers[yes]
            counter += 1
    no += 1

print(numbers)
print(counter)
