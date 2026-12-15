
# try:
#     a = 10
#     b = 0
#     c = a/b
#     print(c)

# except ZeroDivisionError:
#     print("can't divide by zero")

# finally:
#     print("finnaly always print")

age = 10

try:
    if age < 18:
        raise ValueError("age must be required")
    else:
        print("elligible")
except ValueError as e:
    print("Error:",e)
        