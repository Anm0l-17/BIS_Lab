# BIS Lab: Bio-Inspired Systems programs

Python implementations of the 7 lab algorithms, with the output of each run.

| # | Code | Output | Algorithm | Problem |
|---|------|--------|-----------|---------|
| 1 | `01_genetic_algorithm.py` | `outputs/01_genetic_algorithm.txt` | Genetic Algorithm | maximise x², 5-bit |
| 2 | `02_particle_swarm.py` | `outputs/02_particle_swarm.txt` | Particle Swarm | minimise x² + y² |
| 3 | `03_ant_colony_tsp.py` | `outputs/03_ant_colony_tsp.txt` | Ant Colony | TSP, 8 cities |
| 4 | `04_cuckoo_search.py` | `outputs/04_cuckoo_search.txt` | Cuckoo Search | minimise x² + y² |
| 5 | `05_grey_wolf_optimizer.py` | `outputs/05_grey_wolf_optimizer.txt` | Grey Wolf | minimise x² + y² |
| 6 | `06_parallel_cellular.py` | `outputs/06_parallel_cellular.txt` | Parallel Cellular | Rastrigin, 10×10 grid |
| 7 | `07_gene_expression.py` | `outputs/07_gene_expression.txt` | Gene Expression | minimise (x−3)² + (y+2)² |

Run any file with `python3 <file>.py`. Each script sets a fixed random seed, so the output is repeatable.

**Note:** the source Colab notebook was empty, so these programs were written from the lab PDF's pseudocode. The ACO city coordinates are chosen here because the PDF does not list them. The outputs are from these runs, not from the original lab submission.
