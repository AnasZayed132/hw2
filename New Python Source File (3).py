class India:
    def capital(self):
        print("the capital of india is Newdelhi")
    def language(self):
        print("the language of india is hindi")
    def type(self):
        print("its a developing country")

class USA:
    def capital(self):
        print("the capital of USA is WashingtonDC")
    def language(self):
        print("the language of USA is English")
    def type(self):
        print("its a develped country")
ob1=India()
ob2=USA()
for i in (ob1,ob2):
    i.language()
    i.capital()
    i.type()