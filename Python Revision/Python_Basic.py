marks = [56, 78, 45, 91, 67, 83, 39, 72, 88, 60]

total = 0
highest = marks[0]
lowest = marks[0]
count = 0
for mark in marks:
    total += mark
    count += 1
    if mark > highest:
        highest = mark
    if mark < lowest:
        lowest = mark

average = total / count

above_average = 0
for mark in marks:
    if mark > average:
        above_average += 1

print("Total marks:", total)
print("Average marks:", average)
print("Highest mark:", highest)
print("Lowest mark:", lowest)
print("Students scoring above average:", above_average)


print("\nFailed students (below 40):")
for i in range(count):
    if marks[i] < 40:
        print(f"Mark: {marks[i]} at index {i} (Student #{i + 1})")

##Q2

def sentinelcontrolled_entry():
    numbers = []
    even_count = 0
    odd_count = 0

    while True:
        num = int(input('Enter an integer (0 to quit): '))
        if num == 0:
            break
        numbers.append(num)
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    print('Numbers in reverse order: ', end='')
    for i in range(len(numbers) - 1, -1, -1):
        print(numbers[i], end=' ')
    print('\nSecond largest number: ', end='')
    if len(numbers) > 1:
        second_largest = numbers[0]
        for num in numbers[1:]:
            if num > second_largest:
                second_largest = num
        print(second_largest)
    else:
        print('Not enough numbers entered')
    print('Count of even numbers: ', even_count)
    print('Count of odd numbers: ', odd_count)