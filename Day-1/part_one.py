import statistics

with open("input.txt") as input_taken:
   input_list = input_taken.read().split("\n")
   
modes = [i for i in range(3)]
running_total = 1

for index in range(3):
    modes[index] = statistics.mode(input_list)
    input_list = [number for number in input_list if number != modes[index]]
    running_total *= int(modes[index])
    
print(running_total)
