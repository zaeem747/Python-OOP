
try:
    x = int(input("Enter A Number:"))
    print(10/x)
except ZeroDivisionError:
    print("Cannot divide with 0")
except ValueError:
    print("Provide Right Value")
except TypeError:
    print("Check Your Data Type")