from abc import ABC, abstractmethod
class SmartDevice(ABC):
    def show_device(self,name):
        print("device name",name)
    @abstractmethod
    def turn_on(self):
        pass
class Smartlight(SmartDevice):
    def turn_on(self):
        print("light is on")
class SmartFan(SmartDevice):
    def turn_on(self):
        print("fan is on")
class SmartSpeaker(SmartDevice):
    def turn_on(self):
        print("speaker is on")
class SmartTv(SmartDevice):
    def turn_on(self):
        print("the tv is on")
    

#methods of class and subclass's and the calling

ob2=Smartlight()
ob3=SmartFan()
ob4=SmartSpeaker()
ob5=SmartTv()


ob2.show_device("smart light")
ob2.turn_on()
ob3.show_device("smart fan")
ob3.turn_on()
ob4.show_device("smart speaker")
ob4.turn_on()
ob5.show_device("smart tv")
ob5.turn_on()

class security_camera:
    def check_status(self ):
        print("security camera is on")
class doorlock:
    def check_status(self):
        print("door is locked")
print("looping through the door lock and security camera classes\n")

list=[security_camera(),doorlock()]
for lists in list:
    lists.check_status()
    




         

