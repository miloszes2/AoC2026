with open('input.txt', 'r') as file:
    lines = file.readlines()

nums = [int(line.strip()) for line in lines]

dict = {}

for num in nums:
    if num in dict:
        dict[num] += 1
    else:
        dict[num] = 1

keys = list(dict.keys())
values = list(dict.values())

pairs = list(zip(keys, values))
pairs.sort(reverse=True, key=lambda t: t[1])

print(pairs[0][0] * pairs[1][0] * pairs[2][0])
