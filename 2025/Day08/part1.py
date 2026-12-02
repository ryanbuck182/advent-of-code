# Part One
# https://adventofcode.com/2025/day/7

from queue import PriorityQueue
from collections import defaultdict
from math import sqrt, prod

with open("input.txt") as file:
    text = file.read()


def distance(box1, box2):
    return sqrt(pow(box1[0]-box2[0], 2)
                + pow(box1[1]-box2[1], 2)
                + pow(box1[2]-box2[2], 2))


rows = text.splitlines()
boxes = [tuple(map(int, row.split(","))) for row in rows]

print("starting to calculate shortest connections")

# compile a list of the 1000 shortest connections
connections = PriorityQueue()
reached_thousand = False
for a, box1 in enumerate(boxes[:-1]):
    for b, box2 in enumerate(boxes[a + 1:]):
        connections.put((-distance(box1, box2), a, b))

        # if it's over 1000, pop the longest one
        if reached_thousand:
            connections.get()
        elif connections.qsize() >= 1000:
            reached_thousand = True

print("shortest connections calculated")

shortest_connections = [connections.get() for _ in range(connections.qsize())]
shortest_connections.reverse()

print("starting to connect boxes")

circuit_to_boxes = defaultdict(list)  # a dict of circuit numbers to box indices
box_to_circuit = defaultdict(int)  # a dict of box indices to their circuit number (0 means individual circuit)
next_circuit_num = 1
for conn in shortest_connections:
    _, a, b = conn
    a_is_individual = box_to_circuit[a] == 0
    b_is_individual = box_to_circuit[b] == 0

    # if both are individual, create a new circuit
    if a_is_individual and b_is_individual:
        circuit_to_boxes[next_circuit_num].append(a)
        circuit_to_boxes[next_circuit_num].append(b)
        box_to_circuit[a] = next_circuit_num
        box_to_circuit[b] = next_circuit_num
        next_circuit_num += 1
    # if a is individual, add to b's circuit
    elif a_is_individual:
        b_circuit = box_to_circuit[b]
        circuit_to_boxes[b_circuit].append(a)
        box_to_circuit[a] = b_circuit
    # if b is individual, add to a's circuit
    elif b_is_individual:
        a_circuit = box_to_circuit[a]
        circuit_to_boxes[a_circuit].append(b)
        box_to_circuit[b] = a_circuit
    else:
        a_circuit = box_to_circuit[a]
        b_circuit = box_to_circuit[b]

        # if both are in different circuits, add b's circuit to a's circuit
        if a_circuit != b_circuit:
            b_circuit_boxes = circuit_to_boxes[b_circuit]
            for box in b_circuit_boxes:
                circuit_to_boxes[a_circuit].append(box)
                box_to_circuit[box] = a_circuit
            circuit_to_boxes[b_circuit] = []

print("boxes connected")

# get shortest circuits and calculate result
circuit_lengths = [len(c) for c in circuit_to_boxes.values()]
circuit_lengths.sort()
print(circuit_lengths)
result = prod(circuit_lengths[-3:])
print(result)
