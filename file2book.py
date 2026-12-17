import book
import pickle




def books2file(books:list):
    with open('./book.txt',"wb") as f:
        pickle.dump(books,f)



def file2books():
    with open('./book.txt','rb') as f:
        x=pickle.load(f)
    return x

if __name__ == '__main__':
    boo = book.book('11','c语言','tian',2)
    books = []
    books.append(boo)
    print(books)
    books2file(books)