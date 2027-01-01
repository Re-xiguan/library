import book
import file2book
import meta

def systemMenu():
    print("""欢迎进入图书管理系统
    1.通过书号查找书籍
    2.归还书籍
    3.借书
    4.退出""")

def get_select(options:tuple):
    while True:
        option = input("请输入选项：")
        if option in options:
            return option
        else:
            print("请输入正确选项")

def findBookbyid(bm:book.bookManagement,id:str):
    book = bm.findBoodbyid(id)
    return book
    

def returnBook(bm:book.bookManagement,id:str):
    bm.addBookNumbyid(id,1)


def borrowBook(bm:book.bookManagement,id:str):
    book = bm.findBoodbyid(id)
    if(book is None):
        return None
    if(book.count == 0):
        return False
    book.count = book.count - 1
    return True

    
    

def startSystem():
    
    books = file2book.file2books()
    bookManage = book.bookManagement(books)

    return bookManage

def endSystem(bookMange:book.bookManagement):
    file2book.books2file(bookManage.books)

bookManage = startSystem()

systemMenu()
select = get_select(meta.MAIN_MENU_OPTIONS)
while(1):

    if select == '1':
        id = input("请输入你要查找的书籍的id:")
        boo = findBookbyid(bookManage,id)
        while True:
            if(boo is None):
                print("你输入的图书id不存在，请查正后再输。")
                print("回到主菜单按q")
                id = input()
                if id == 'q':
                    break
                boo = findBookbyid(bookManage,id)
            else:
                boo.show()
                break
    elif select == '2':
        id = input("请输入你要归还的书籍的id:")
        returnBook(bookManage,id)

    elif select == '3':
        id = input("请输入你要借出的书籍的id:")
        success = borrowBook(bookManage,id)
        if(success == False):
            print("该本书已经被全部借出")
        elif success is None:
            print("你所借的书籍不存在")
        else:
            print("成功借书")
    elif select == '4':
        endSystem(bookManage)
        break
        
    systemMenu()
    select = get_select(meta.MAIN_MENU_OPTIONS)

