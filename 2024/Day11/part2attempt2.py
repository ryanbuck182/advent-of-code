# Part Two Attempt Two
# with help from https://github.com/yearlongmason
# https://adventofcode.com/2024/day/11#part2

with open("input.txt") as file:
    text = file.read()

stones = list(map(int, text.split()))


# Returns the number of digits an integer has
def digit_count(num: int) -> int:
    length = 0
    while num != 0:
        num //= 10
        length += 1
    return length


# Returns the amount of stones a given stone would turn into after count number of blinks
def blink(stone: int, count: int) -> int:
    for i in range(count):


    # Blinked the specified amount
    if count == 0:
        return 1

    # O turns into 1
    if stone == 0:
        return blink(1, count - 1)

    # Even number of digits
    digits = digit_count(stone)
    if digits % 2 == 0:
        left_stone = stone // pow(10, digits // 2)
        right_stone = stone - (left_stone * pow(10, digits // 2))
        return blink(left_stone, count - 1) + blink(right_stone, count - 1)

    # Otherwise, multiply by 2024
    return blink(stone * 2024, count - 1)


stone_count = 0
for stone in stones:
    print("Current Count:", stone_count)
    stone_count += blink(stone, 75)
print("Total Count:", stone_count)
