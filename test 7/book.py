#1. Using Modules concept
# Create a class to store book details (bid, name, price and author).
# a. Add Book
# b. Delete book by id
# c. Display all books
# d. Search book by id

class Book:

    def __init__(self):
        self.d = {}


    def display(self):
            for i in self.d:
                print(f'Book ID : {i}')
                print(f'Name : {self.d[i]["name"]}')
                print(f'Price : {self.d[i]["price"]}')
                print(f'Author : {self.d[i]["author"]}')
                print('\n')

    def add(self):
        bid = int(input('enter book id : '))
        name = input('enter book name : ')
        price = int(input('enter book price : '))
        author = input('enter book author : ')

        self.d[bid] = {'name': name, 'price': price, 'author': author}

        print('book added successfully')

    def delete(self):
        bid = int(input('enter book id to delete : '))

        if(bid in self.d):
            del self.d[bid]
            print('book deleted successfully')
        else:
            print('book not found')


    def search(self):
     bid = int(input('enter book id to search : '))

     if(bid in self.d):
        self.displayBook(bid)
     else:
        print('book not found')