class account:
    def __init__(self,owner,pin):
        self.owner=owner
        self.__pin=pin
    def show_pin_statuse(self):
        print("pin owner",self.owner)
    def check_pin(self,entered_pin):
        if entered_pin==self.__pin:
            print("entered correct pin access granted")
        else:
            print("acces denied try again")
    def set_pin(self,new_pin):
        if len(self.__pin)==4:
            self.__pin==new_pin
            print("pin succesfully updated")
        else:
            print("the pin was not updated either becouse the pin length wasnt 4 digits long")
    def __str__(self):
        return "account holder :"+self.owner
my_account=account("anas","1347")
print(my_account)
my_account.__pin="9999"
print("i tried to change  the pin directly proof that it didnt work :","the first output is the old pin the second is the one that wasnt done properly\n")
my_account.check_pin("1347")
my_account.check_pin("9999")
my_account.set_pin("9999")
print("the pin was now changed properly :",my_account)