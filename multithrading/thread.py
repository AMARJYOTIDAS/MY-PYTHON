
# Sathish Rameshkumar
# 22:57
# Multi thread
# It Allows multiple threads to run concurrently within a single program.

# Example : 
# Same time we can perform : watching a movie in netflix and download some content in youtube 

import threading
import time

def task1():
   for i in range(5):
       print("Task 1:",i)
       time.sleep(1)

def task2():
   for i in range(5):
       print("Task 2:",i)
       time.sleep(1)

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()

t1.join()
t2.join()

print("Task completed")