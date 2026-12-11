# Genetic Algorithm: maximise f(x) = x^2, x in 0..31 (5-bit strings)
import random

N, L, PC, PM, G, PATIENCE = 6, 5, 0.8, 0.05, 20, 10
random.seed(1)

def decode(bits): return int(bits, 2)
def fitness(bits): return decode(bits) ** 2

def roulette(pop, fit):
    r = random.uniform(0, sum(fit))
    running = 0
    for s, f in zip(pop, fit):
        running += f
        if running >= r:
            return s
    return pop[-1]

def mutate(s):
    return ''.join(('10'[int(b)] if random.random() < PM else b) for b in s)

pop = [''.join(random.choice('01') for _ in range(L)) for _ in range(N)]
best, best_fit, stall = None, -1, 0
for gen in range(1, G + 1):
    fit = [fitness(s) for s in pop]
    k = max(range(N), key=lambda i: fit[i])
    if fit[k] > best_fit:
        best, best_fit, stall = pop[k], fit[k], 0
        print(f"gen {gen}: new best {best} x={decode(best)} f={best_fit}")
    else:
        stall += 1
    if stall >= PATIENCE:
        print(f"stopped at gen {gen}: no gain for {PATIENCE} generations")
        break
    new = [best]
    while len(new) < N:
        p1, p2 = roulette(pop, fit), roulette(pop, fit)
        if random.random() < PC:
            c = random.randint(1, L - 1)
            c1, c2 = p1[:c] + p2[c:], p2[:c] + p1[c:]
        else:
            c1, c2 = p1, p2
        new += [mutate(c1), mutate(c2)]
    pop = new[:N]
print(f"RESULT: best={best} x={decode(best)} f={best_fit}")
