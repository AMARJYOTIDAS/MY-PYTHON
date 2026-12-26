
import threading
import time

def sum(a,b):
    sum = a + b
    print("Sum of two numbers is:",sum)
    time.sleep(1)


def substraction(a,b):
    sub = a - b
    print("Subtraction of two numbers is:",sub )
    time.sleep(2)

def multiplication(a,b):
    mul = a * b
    print("Multiplication of two numbers is:",mul)
    time.sleep(2)

def division(a,b):
    div = a / b
    print("Division of two numbers is:",div)
    time.sleep(2)

t1 = threading.Thread(target = sum, args=(2,3))
t2 = threading.Thread(target = substraction, args=(5,3))
t3 = threading.Thread(target = multiplication, args=(2,3))
t4 = threading.Thread(target = division, args=(10,2))

t1.start()
t2.start()
t3.start()
t4.start()

t1.join()
t2.join()
t3.join()
t4.join()
