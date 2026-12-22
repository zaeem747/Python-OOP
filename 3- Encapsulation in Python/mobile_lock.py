class MobilePhone:
    def __init__(self, password):
        self.__password = password

    def unlock(self,password):
        if password == self.__password:
            return "Phone Unlock"
        else:
            return "Incorrect Password"

mp = MobilePhone("099877")
print(mp.unlock("099877"))