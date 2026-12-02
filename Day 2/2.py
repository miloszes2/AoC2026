with open('input.txt', 'r') as file:
    instructions = file.readline().strip()


ORDER = 'roygbv'
distances = {letter: i for i, letter in enumerate(ORDER)}


# Part two - rearranging
num_of_red = instructions.count('r')
without_red = list(filter(lambda c: c != 'r', instructions))
without_red.sort(key=lambda x: distances[x], reverse=True)

new_instructions = ['r']*num_of_red + without_red

total_distance = distances[new_instructions[0]]
if not total_distance:
    total_distance += 6

# Part one

for i in range(1, len(new_instructions)):
    if distances[new_instructions[i]] - distances[new_instructions[i-1]]:
        total_distance += (distances[new_instructions[i]] - distances[new_instructions[i-1]])%6
    else:
        total_distance += 6

print(total_distance)

