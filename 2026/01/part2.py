# Part Two
# https://adventofcode.com/2026/day/1#part2

# This is the same exact thing as part 1 just with the list sorted in ascending instead of descending order

from collections import defaultdict

with open("input.txt") as file:
    text = file.read()

ids = map(int, text.split())

# count the occurances of each id
id_dict = defaultdict(int)
for id in ids:
    id_dict[id] += 1

# convert dict to list of tuples
id_occurrences_list = list(id_dict.items())

# sort tuples by number of occurances
id_occurrences_list.sort(key=lambda pair: pair[1])

# get top three ids
top_three_pairs = id_occurrences_list[:3]
top_three_ids = [pair[0] for pair in top_three_pairs]

# multiply top three ids
result = 1
for id in top_three_ids:
    result *= id

print(result)
