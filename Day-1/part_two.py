from collections import Counter

with open("input.txt") as input_taken:
    input_list = input_taken.read().split("\n")

input_list.sort()

counts = Counter(input_list)

modes_rec = []
index = 3



while not len(modes_rec) >= index:
    minimum_value = min(counts.values())
    
    modes_temp = [key for key, value in counts.items() if value == minimum_value]
    
    for value in modes_temp:
        modes_rec.append(value)
        counts.pop(value)
        

modes_rec.sort()

running_total = 1

for value in modes_rec:
    running_total *= int(value)
    
print(running_total)