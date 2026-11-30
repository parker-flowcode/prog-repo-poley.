#Ejercicio1 Ventas
import multiprocessing
import os

def calculate_sales(store_name, aomunts, result_queue):
    total = sum(aomunts)
    result_queue.put((store_name, total, os.getpid()))

if __name__ == "__main__":
    sales_by_store = {
        "Centro": [120, 80, 50],
        "Nervion": [45, 60, 125],
        "Triana": [90, 110, 75]
    }


    result_queue = multiprocessing.Queue()
    processes = []

    for store_name, amounts in sales_by_store.items():
        p = multiprocessing.Process(
            target=calculate_sales,
            args=(store_name, amounts, result_queue)
        )
        processes.append(p)
        p.start()

    total_sales = 0
    for _ in processes:
        store_name, total, pid = result_queue.get()
        print(f"{store_name}: {total} € (PID: {pid})")
        total_sales += total
        if total == max(sum(amounts) for amounts in sales_by_store.values()):
            highest_sales_store = store_name
            highest_sales_amount = total

    for p in processes:
        p.join()

    print("TOTAL GENERAL:", total_sales, "€")
    print("TIENDA CON MÁS VENTAS:", highest_sales_store, " ", highest_sales_amount, "€")