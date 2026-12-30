
#当前的数是按类划分的，同一类数共享同一个id
class book:
    def __init__(self,id,name,author,count):
        self.id = id
        self.name = name 
        self.author = author
        self.count = count

    def show(self):
        print(f'书名：{self.name}\n作者：{self.author}\n数量：{self.count}\n')

# Book management class

class bookManagement:
    def __init__(self,books:list[book]):
        self.books = books

    def findBoodbyid(self,id:str):
        for book in self.books:
            if book.id == id:
                return book

        return None

    def createBookbyinfo(self,id,name,author,count):
        book = book(id,name,author,count)
        return book

    def addBookNumbyid(self,id:str,num:int):
        book = self.findBoodbyid(id)
        if(book is None):
            pass
        else:
            book.count += num

    def updateBookNameByid(self,id,name):
        book = self.findBoodbyid(id)

        if(book is None):
            return None
        else:
            book.name = name

    def updateBookAuthorByid(self,id,author):
            book = self.findBoodbyid(id)
    
            if(book is None):
                return None
            else:
                book.author = author
    def updateBookCountByid(self,id,count):
            book = self.findBoodbyid(id)
    
            if(book is None):
                return None
            else:
                book.count = count
    

    