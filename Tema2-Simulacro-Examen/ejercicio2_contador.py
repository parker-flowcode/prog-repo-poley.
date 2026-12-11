# Ejercicio 2: Contador
import multiprocessing

def increase_counter(counter, lock, repetitions):
    for _ in range(repetitions):
        with lock:
            counter.value += 1

if __name__ == "__main__":
    counter = multiprocessing.Value("i", 0)
    # El Lock evita condiciones de carrera asegurando que solo un proceso modifique el contador a la vez.
    lock = multiprocessing.Lock()
    processes = []

    for _ in range(4):
        p = multiprocessing.Process(target=increase_counter, args=(counter, lock, 500))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("Resultado esperado: 2000")
    print("Resultado obtenido:", counter.value)