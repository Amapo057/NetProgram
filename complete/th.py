import _thread
import time

def worker(thread_id, delay):
    count = 0
    while count < 5:
        time.sleep(delay)
        count += 1
        print(f"thread {thread_id}: {time.ctime(time.time())} - {count}")

_thread.start_new_thread(worker, (1, 1))
_thread.start_new_thread(worker, (2, 2))
time.sleep(10)