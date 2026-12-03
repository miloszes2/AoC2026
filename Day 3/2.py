with open('input.txt', 'r') as file:
    lines = file.readlines()

trees = [list(line.strip()) for line in lines]
m = len(trees)
n = len(trees[0])
n_squares = 0

# x is a length of square -1
for x in range(1, min(m,n)):
    for i in range(m-x):
        for j in range(n-x):
            for r in range(x):
                t1 = trees[i+r][j]
                t2 = trees[i][j+x-r]
                t3 = trees[i+x][j+r]
                t4 = trees[i+x-r][j+x]
                
                if t1 == t2 == t3 == t4 == '#':
                    n_squares += 1

print(n_squares)
