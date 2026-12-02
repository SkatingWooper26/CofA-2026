
with open("input.txt") as input_taken:
    input_received = input_taken.read()

target_values = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

sort_values = {
    "r": 0,
    "o": 5,
    "y": 4,
    "g": 3,
    "b": 2,
    "v": 1
}

input_sorted = "".join(sorted(input_received, key = sort_values.get))

print(input_sorted)

current_position = 0
distance_travelled = 0

for index in range(len(input_sorted)):
    calculation = (target_values[input_sorted[index]] - current_position) % 6
    if calculation == 0:
        calculation = 6
    
    current_position += calculation

print(current_position)