import book
import file2book

def systemMenu():
    print("""欢迎进入图书管理系统
    1.通过书号查找书籍
    2.归还书籍
    3.借书
    4.退出""")


def findBookbyid(bm:book.bookManagement,id:str):
    book = bm.findBoodbyid(id)
    return book
    

def returnBook(bm:book.bookManagement,id:str):
    bm.addBookNumbyid(id,1)


def borrowBook(bm:book.bookManagement,id:str):
    book = bm.findBoodbyid(id)
    book.count = book.count - 1

    
    

def startSystem():
    
    books = file2book.file2books()
    bookManage = book.bookManagement(books)

    return bookManage

bookManage = startSystem()

systemMenu()
select =int(input("请输入你要选择的功能："))
while(1):
    while(1):
        if select == 1:
            id = input("请输入你要查找的书籍的id")
            book = findBookbyid(bookManage,id)
            book.show()
            break
        elif select == 2:
            id = input("请输入你要归还的书籍的id")
            returnBook(bookManage,id)
            break
        elif select == 3:
            id = input("请输入你要借出的书籍的id")
            borrowBook(bookManage,id)
            break
        elif select == 4:
            break
        else:
            print("请输入正确选项")
    if(select == 4):
        break
    systemMenu()
    select =int(input("请输入你要选择的功能："))

