# Gene Expression Algorithm: minimise f(x, y) = (x-3)^2 + (y+2)^2
import random

N, GENES, PC, PM, G, K = 30, 12, 0.8, 0.05, 60, 3
random.seed(1)

def express(c):
    out = []
    for start in (0, 6):
        value = int(''.join(map(str, c[start:start + 6])))
        out.append(-10 + 20 * value / 999999)
    return out

def fitness(c):
    x, y = express(c)
    return (x - 3) ** 2 + (y + 2) ** 2

def tournament(pop, fit):
    idx = random.sample(range(len(pop)), K)
    return pop[min(idx, key=lambda i: fit[i])]

pop = [[random.randrange(10) for _ in range(GENES)] for _ in range(N)]
best, best_fit = None, float('inf')
for gen in range(1, G + 1):
    fit = [fitness(c) for c in pop]
    k = min(range(N), key=lambda i: fit[i])
    if fit[k] < best_fit:
        best, best_fit = pop[k][:], fit[k]
    new = [best[:]]
    while len(new) < N:
        p1, p2 = tournament(pop, fit), tournament(pop, fit)
        if random.random() < PC:
            c = random.randint(1, GENES - 1)
            c1, c2 = p1[:c] + p2[c:], p2[:c] + p1[c:]
        else:
            c1, c2 = p1[:], p2[:]
        for ch in (c1, c2):
            for g in range(GENES):
                if random.random() < PM:
                    ch[g] = random.randrange(10)
        new += [c1, c2]
    pop = new[:N]

fit = [fitness(c) for c in pop]
k = min(range(N), key=lambda i: fit[i])
if fit[k] < best_fit:
    best, best_fit = pop[k][:], fit[k]
x, y = express(best)
print(f"RESULT: genotype={''.join(map(str, best))} x={x:.4f} y={y:.4f} f={best_fit:.3e}")
