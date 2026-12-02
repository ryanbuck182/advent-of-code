# Part One
# https://adventofcode.com/2024/day/11

with open("input.txt") as file:
    text = file.read()

stones = list(map(int, text.split()))


# Returns a list of stones the stone would turn into after count number of blinks
def blink(stone: int, count: int) -> list[int]:
    if count == 0:
        return [stone]
    elif stone == 0:
        return blink(1, count - 1)
    elif len(str(stone)) % 2 == 0:
        str_stone = str(stone)
        mid = int(len(str_stone) / 2)
        left_stone, right_stone = int(str_stone[:mid]), int(str_stone[mid:])
        return blink(left_stone, count - 1) + blink(right_stone, count - 1)
    else:
        return blink(stone * 2024, count - 1)


new_stones = []
for stone in stones:
    new_stones += blink(stone, 25)

print(len(new_stones))
