with open('input.txt', 'r') as file:
    lines = file.readlines()

instructions = [line.strip() for line in lines]

total_num_of_instructions = 0
for instruction in instructions:
    n = len(instruction)
    for jump in range(1, n):
        is_enough = True
        for offset in range(jump):
            i = offset
            color = instruction[i]
            i = offset + jump
            while i < n:
                if instruction[i] != color and instruction[i] != '?' and color != '?':
                    is_enough = False
                    break
                color = instruction[i] if instruction[i] != '?' else color
                i += jump
            if not is_enough:
                break
        if is_enough:
            total_num_of_instructions += jump
            break
    else:
        total_num_of_instructions += n

print(total_num_of_instructions)