#Ejercicio 3: Pool
from multiprocessing import Pool

def sum_even_numbers(limit):
    total = sum(i for i in range(limit + 1) if i % 2 == 0)
    return total    

if __name__ == "__main__":
    limits = [10, 15, 20, 25]
    with Pool(processes=2) as pool:
        results = pool.map(sum_even_numbers, limits)

    for limit, total in zip(limits, results):
        print(f"{limit} -> {total}")
    print("SUMA FINAL:", sum(results))