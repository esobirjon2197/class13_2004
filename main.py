
# 13-m
class Door:
    def __init__(self, is_open):
        self.is_open = is_open

    def check(self):
        if self.is_open == True:
            print("Eshik ochiq")
        else:
            print("Eshik yopiq")

d1 = Door(True)

d1.check()
