# Particle Swarm Optimisation: minimise f(x, y) = x^2 + y^2
import random

N, W, C1, C2, T, LO, HI, VMAX = 30, 0.7, 1.5, 1.5, 50, -10, 10, 4
random.seed(1)

def f(p): return p[0] ** 2 + p[1] ** 2
def clamp(v, a, b): return max(a, min(b, v))

x = [[random.uniform(LO, HI) for _ in range(2)] for _ in range(N)]
v = [[random.uniform(-VMAX, VMAX) for _ in range(2)] for _ in range(N)]
pbest = [p[:] for p in x]
gbest = min(pbest, key=f)[:]

for t in range(1, T + 1):
    for i in range(N):
        for d in range(2):
            r1, r2 = random.random(), random.random()
            v[i][d] = clamp(W * v[i][d] + C1 * r1 * (pbest[i][d] - x[i][d])
                            + C2 * r2 * (gbest[d] - x[i][d]), -VMAX, VMAX)
            x[i][d] = clamp(x[i][d] + v[i][d], LO, HI)
        if f(x[i]) < f(pbest[i]):
            pbest[i] = x[i][:]
        if f(x[i]) < f(gbest):
            gbest = x[i][:]
    if f(gbest) < 1e-12:
        break
print(f"RESULT after {t} iterations: gbest=({gbest[0]:.6f}, {gbest[1]:.6f}) f={f(gbest):.3e}")
