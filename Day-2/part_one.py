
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

current_position = 0
distance_travelled = 0

for index in range(len(input_received)):
    calculation = (target_values[input_received[index]] - current_position) % 6
    if calculation == 0:
        calculation = 6
    
    current_position += calculation

print(current_position)