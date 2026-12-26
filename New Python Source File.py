from abc import ABC , abstractmethod
class Absclass(ABC):
  def print(self,x=0):
    print("passed-in")

  def task (self):
    print("we are inside absclass")

class test_class(Absclass):
  def task(self):
    print(("this is the sub class that inherates from the first class"))
ob1=test_class()
ob1.task()
ob1.print()
  