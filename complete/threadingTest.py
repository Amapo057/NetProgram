import threading

def sum(low, high):
    total = 0
    for i in range(low, high):
        total = total + i
    print(f"subthread: {total}\n")

t = threading.Thread(target=sum, args=(1, 10000))
t.start()
print("MainThread\n")