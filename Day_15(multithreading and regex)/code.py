
import threading
import time

# 1. Normal Function
def task():
    print("Task is running")
    time.sleep(2)
    print("Task completed")

task()


# 2. Creating a Thread
def task1():
    print("Thread is running")

t1 = threading.Thread(target=task1)
t1.start()
t1.join()

print("Main thread completed")


# 3. Running Multiple Threads
def task2(name):
    print(name, "is running")
    time.sleep(2)
    print(name, "completed")

t1 = threading.Thread(target=task2, args=("Thread 1",))
t2 = threading.Thread(target=task2, args=("Thread 2",))

t1.start()
t2.start()

t1.join()
t2.join()

print("All threads completed")


# 4. Using Multiple Functions
def download():
    print("Downloading started")
    time.sleep(3)
    print("Download completed")

def upload():
    print("Uploading started")
    time.sleep(2)
    print("Upload completed")

t1 = threading.Thread(target=download)
t2 = threading.Thread(target=upload)

t1.start()
t2.start()

t1.join()
t2.join()


# 5. Using Thread Names
def worker():
    print("Current Thread:", threading.current_thread().name)

t1 = threading.Thread(target=worker, name="Worker-1")
t2 = threading.Thread(target=worker, name="Worker-2")

t1.start()
t2.start()

t1.join()
t2.join()


# 6. Checking Thread Status
def task3():
    time.sleep(2)
    print("Task finished")

t1 = threading.Thread(target=task3)

print("Before starting:", t1.is_alive())

t1.start()

print("After starting:", t1.is_alive())

t1.join()

print("After completion:", t1.is_alive())


# 7. Using Threading with a Loop
def print_numbers():
    for i in range(1, 6):
        print("Number:", i)
        time.sleep(1)

def print_letters():
    for i in ["A", "B", "C", "D", "E"]:
        print("Letter:", i)
        time.sleep(1)

t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

t1.start()
t2.start()

t1.join()
t2.join()


# 8. Using a Lock
count = 0
lock = threading.Lock()

def increment():
    global count

    for i in range(100000):
        with lock:
            count += 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final Count:", count)


# 9. Daemon Thread
def background_task():
    while True:
        print("Background task running")
        time.sleep(1)

t1 = threading.Thread(target=background_task, daemon=True)

t1.start()

time.sleep(3)

print("Main program completed")
