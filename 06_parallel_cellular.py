# Parallel Cellular Algorithm: minimise Rastrigin on a 10x10 wrap-around grid
import math
import random

R, C, T, S0, LO, HI, D = 10, 10, 100, 0.5, -5.12, 5.12, 2
random.seed(1)

def f(p): return 10 * D + sum(x * x - 10 * math.cos(2 * math.pi * x) for x in p)
def clamp(v): return max(LO, min(HI, v))
def rand_point(): return [random.uniform(LO, HI) for _ in range(D)]

grid = [[rand_point() for _ in range(C)] for _ in range(R)]
fit = [[f(grid[i][j]) for j in range(C)] for i in range(R)]
best = min((grid[i][j] for i in range(R) for j in range(C)), key=f)[:]

for t in range(1, T + 1):
    sigma = S0 * (1 - t / T) + 0.001
    new = [[None] * C for _ in range(R)]
    for i in range(R):                       # read the OLD grid only
        for j in range(C):
            cell = grid[i][j]
            nb = cell
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    ni, nj = (i + di) % R, (j + dj) % C
                    if fit[ni][nj] < f(nb):
                        nb = grid[ni][nj]
            new[i][j] = [clamp(cell[d] + random.random() * (nb[d] - cell[d])
                               + sigma * random.gauss(0, 1)) for d in range(D)]
    for i in range(R):                       # replace only if better
        for j in range(C):
            fn = f(new[i][j])
            if fn < fit[i][j]:
                grid[i][j], fit[i][j] = new[i][j], fn
    cand = min((grid[i][j] for i in range(R) for j in range(C)), key=f)
    if f(cand) < f(best):
        best = cand[:]
print(f"RESULT: best=({best[0]:.6f}, {best[1]:.6f}) f={f(best):.6f}")
