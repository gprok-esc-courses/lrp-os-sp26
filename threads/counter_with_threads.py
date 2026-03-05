import random
import time
from threading import Thread 


def counter(id):
    for i in range(10):
        print(f"{id}: {i}")
        # Imitate process is idle
        time.sleep(random.randint(2, 6))


ids = "ABCDE"
threads = []
start_time = time.time()
for id in ids:
    th = Thread(target=counter, args=(id,))
    threads.append(th)
    th.start()
for th in threads:
    th.join()
end_time = time.time()

print(f"Total Duration: {end_time - start_time}")