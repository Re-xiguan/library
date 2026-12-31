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
    book.count = book.count - 1

    
    

def startSystem():
    
    books = file2book.file2books()
    bookManage = book.bookManagement(books)

    return bookManage

bookManage = startSystem()

systemMenu()
select = get_select(meta.MAIN_MENU_OPTIONS)
while(1):
    while(1):
        if select == '1':
            id = input("请输入你要查找的书籍的id:")
            boo = findBookbyid(bookManage,id)
            if(boo is None):
                print("你输入的图书id不存在，请查正后再输。")
                print("回到主菜单按2")
            else:
                boo.show()
            break
        elif select == '2':
            id = input("请输入你要归还的书籍的id:")
            returnBook(bookManage,id)
            break
        elif select == '3':
            id = input("请输入你要借出的书籍的id:")
            borrowBook(bookManage,id)
            break
        elif select == '4':
            break
        
    if(select == '4'):
        break
    systemMenu()
    select = get_select(meta.MAIN_MENU_OPTIONS)

