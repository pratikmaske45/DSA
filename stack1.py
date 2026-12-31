class stack:
    def __init__(self):
        self.books = []

    def push(self):
        acc_no = int(input("Enter the accession number for book:"))
        title = input("Enter the title of book:")
        author = input("Enter the author of book:")

        book = {
            "acc_no":acc_no,
            "Title":title,
            "author":author
        }

        self.books.append(book)
        print("The book added successfully!")

    def pop(self):
        if len(self.books) == 0:
            print("The stack is empty:")
        else:
            book  = self.books.pop()
            print("Deleted Book",book)

    def peek(self):
        if len(self.books)==0:
            print("The stack is empty:")
        else:
            print("The top book is:",self.books[-1])

    def display(self):
        if len(self.books)==0:
            print("The stack is empty:")
        else:
            print("The books in stack:")
            for book in reversed(self.books):
                print(book)

    def search(self):
        acc_no =  int(input("Enter the accession number to search:"))
        for book in self.books:
            if book["acc_no"] == acc_no:
                print("The book is found:",book)
                return 
        print("Book not found:")

    def count(self):
        
        print("Count of books is:",len(self.books))


s1 = stack()

while True:
    print("------------------ Liabrary Mangement System--------------------")
    print("                            1: push")
    print("                            2: pop")
    print("                            3: peek")
    print("                            4: display")
    print("                            5: search")
    print("                            6: count")
    print("                            7: Exit")


    ch = int(input("Enter your choice:"))

    if ch ==1:
        s1.push()

    elif ch == 2:
        s1.pop()

    elif ch == 3:
        s1.peek()

    elif ch == 4:
        s1.display()

    elif ch == 5:
        s1.search()

    elif ch == 6:
        s1.count()

    elif ch == 7:
        print("Thank You!")
        break
    else:
        print("Invaid choice:")
    


    


        

    
    


