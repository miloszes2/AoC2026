with open('input.txt', 'r') as file:
    instructions = file.readline().strip()


ORDER = 'roygbv'
distances = {letter: i for i, letter in enumerate(ORDER)}

total_distance = distances[instructions[0]]
if not total_distance:
    total_distance += 6

for i in range(1, len(instructions)):
    if distances[instructions[i]] - distances[instructions[i-1]]:
        total_distance += (distances[instructions[i]] - distances[instructions[i-1]])%6
    else:
        total_distance += 6

print(total_distance)

