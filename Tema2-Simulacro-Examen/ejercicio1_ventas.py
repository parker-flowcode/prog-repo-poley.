#Ejercicio1 Ventas
import multiprocessing
import os

def calculate_sales(store_name, amounts, result_queue):
    total = sum(amounts)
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

    results = {}
    for _ in range(len(sales_by_store)):
        store_name, total, pid = result_queue.get()
        results[store_name] = (total, pid)

    total_sales = 0
    highest_sales_store = None
    highest_sales_amount = -1

    for store_name in sales_by_store:
        total, pid = results[store_name]
        print(f"{store_name}: {total} € (PID: {pid})")
        total_sales += total
        if total > highest_sales_amount:
            highest_sales_amount = total
            highest_sales_store = store_name

    print(f"TOTAL GENERAL: {total_sales} €")
    print(f"TIENDA CON MÁS VENTAS: {highest_sales_store} ({highest_sales_amount} €)")

    for p in processes:
        p.join()