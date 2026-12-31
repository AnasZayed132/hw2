class library:
   def book_status(self,author,is_borrowed):
      self.author=author
      self.is_borrowed=is_borrowed
      pass
class book1(library):
   def book_status(self,author,is_borrowed):
      self.author=author
      self.is_borrowed=is_borrowed
      print("author is ",self.author," and its ",self.is_borrowed)
   def borrow(self):
      is_borrowed=input("type yes if you want to borrow this book")
      if is_borrowed=="yes":
        borrowed=input("witch book book 1,2 or 3")
        if borrowed=="book2":
         self.is_borrowed=True
        else:
           print("this is book one  wait till the book your borrowing comes up")
        
   def return_book(self):
      returning=input("are you returning a book type yes if you want to type no if you dont ")
      if returning =="yes":
        retun=input("witch book book1,book2 or book3")
      if retun=="book1":
        self.is_borrowed=False

class book2(library):
   def book_status(self,author,is_borrowed):
      self.author=author
      self.is_borrowed=is_borrowed
      print("author is ",self.author," and its ",self.is_borrowed)
   def borrow(self):
      is_borrowed=input("type yes if you want to borrow this book")
      if is_borrowed=="yes":
        borrowed=input("witch book book 1,2 or 3")
        if borrowed=="book2":
            self.is_borrowed=True
        else:
            print("this is book one  wait till the book your borrowing comes up")
         
   def return_book(self):
      returning=input("are you returning a book type yes if you want to type no if you dont ")
      if returning =="yes":
        retun=input("witch book book1,book2 or book3")
      if retun=="book2":
        self.is_borrowed=False

class book3(library):
   def book_status(self,author,is_borrowed):
      self.author=author
      self.is_borrowed=is_borrowed
      print("author is ",self.author," and its ",self.is_borrowed)
   def borrow(self):
      is_borrowed=input("type yes if you want to borrow this book")
      if is_borrowed=="yes":
        borrowed=input("witch book book 1,2 or 3")
        if borrowed=="book3":
         self.is_borrowed=True
   def return_book(self):
      returning=input("are you returning a book type yes if you want to type no if you dont ")
      if returning =="yes":
        retun=input("witch book book1,book2 or book3")
      if retun=="book3":
        self.is_borrowed=False
ob1=book

         
