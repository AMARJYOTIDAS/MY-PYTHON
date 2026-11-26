# class enCap:
#     def __init__(self):
#         print("the dog is barking")

# class cat:
#     def __init__(self):
#         print("the cat is meow")

# en1 = enCap()        
class bankAccount:
    def __init__(self, balance):
        self.balance = balance


account = bankAccount(10000)
print(account.balance)
account.balance = -5000

print(account.balance)