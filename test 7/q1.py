from book import Book

b = Book()

while(True):
    print('1. Add Book')
    print('2. Delete Book')
    print('3. Display All Books')
    print('4. Search Book')
    print('5. Exit')

    ch = int(input('enter your choice : '))

    if(ch == 1):
        b.add()
    elif(ch == 2):
        b.delete()  
    elif(ch == 3):
        b.display()
    elif(ch == 4):
        b.search()
    elif(ch == 5):
        print('Exit ')
        break
    else:
        print('invalid input')