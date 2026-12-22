class InvalidAgeError(Exception):
    pass

def check_age(age):
    if age < 18:
        raise InvalidAgeError("Age Must be Above than 18")
    print("Sucessfully Acessable!")

try:
    check_age(32)
except InvalidAgeError as e:
    print("Custom Error is Caught: ",e)