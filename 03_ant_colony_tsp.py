# Ant Colony Optimisation: Travelling Salesman, 8 cities
# City coordinates are chosen here (the PDF does not give them).
import math
import random
from itertools import permutations

random.seed(1)
cities = [(0, 0), (2, 6), (5, 2), (7, 7), (6, 12), (1, 9), (9, 1), (4, 4)]
n = len(cities)
ALPHA, BETA, RHO, Q, M, T = 1, 2, 0.5, 100, 10, 50

d = [[math.dist(a, b) for b in cities] for a in cities]
eta = [[0 if i == j else 1 / d[i][j] for j in range(n)] for i in range(n)]
tau = [[1.0] * n for _ in range(n)]

def tour_len(t): return sum(d[t[i]][t[(i + 1) % n]] for i in range(n))

best_tour, best_len = None, float('inf')
for it in range(T):
    ant_tours = []
    for _ in range(M):
        tour = [random.randrange(n)]
        while len(tour) < n:
            i = tour[-1]
            cand = [j for j in range(n) if j not in tour]
            w = [tau[i][j] ** ALPHA * eta[i][j] ** BETA for j in cand]
            tour.append(random.choices(cand, weights=w)[0])
        L = tour_len(tour)
        ant_tours.append((tour, L))
        if L < best_len:
            best_tour, best_len = tour[:], L
    for i in range(n):
        for j in range(n):
            tau[i][j] *= (1 - RHO)
    for tour, L in ant_tours:
        for i in range(n):
            a, b = tour[i], tour[(i + 1) % n]
            tau[a][b] += Q / L
            tau[b][a] = tau[a][b]

brute = min(tour_len([0] + list(p)) for p in permutations(range(1, n)))
print(f"ACO best tour: {best_tour}, length = {best_len:.3f}")
print(f"Brute-force optimum length = {brute:.3f}")
