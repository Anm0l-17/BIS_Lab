# Cuckoo Search: minimise f(x, y) = x^2 + y^2
import math
import random

N, PA, ALPHA, BETA, T, LO, HI = 25, 0.25, 0.5, 1.5, 100, -10, 10
random.seed(1)

SIGMA_U = (math.gamma(1 + BETA) * math.sin(math.pi * BETA / 2)
           / (math.gamma((1 + BETA) / 2) * BETA * 2 ** ((BETA - 1) / 2))) ** (1 / BETA)

def f(p): return p[0] ** 2 + p[1] ** 2
def clamp(v): return max(LO, min(HI, v))
def rand_point(): return [random.uniform(LO, HI) for _ in range(2)]

def levy_step():
    u = random.gauss(0, SIGMA_U)
    v = random.gauss(0, 1)
    return u / abs(v) ** (1 / BETA)

print(f"sigma_u for beta={BETA}: {SIGMA_U:.4f}")
nests = [rand_point() for _ in range(N)]
best = min(nests, key=f)[:]
for t in range(T):
    for i in range(N):
        new = [clamp(nests[i][d] + ALPHA * levy_step() * (nests[i][d] - best[d])) for d in range(2)]
        if f(new) < f(nests[i]):
            nests[i] = new
    k = int(PA * N)
    for i in sorted(range(N), key=lambda i: f(nests[i]), reverse=True)[:k]:
        nests[i] = rand_point()
    c = min(nests, key=f)
    if f(c) < f(best):
        best = c[:]
print(f"RESULT: best=({best[0]:.6f}, {best[1]:.6f}) f={f(best):.3e}")
