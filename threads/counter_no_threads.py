import random 
import time

def counter(id):
    for i in range(10):
        print(f"{id}: {i}")
        # Imitate process is idle
        time.sleep(random.randint(2, 6))


ids = "ABCDE"
start_time = time.time()
for id in ids:
    counter(id)
end_time = time.time()

print(f"Total Duration: {end_time - start_time}")