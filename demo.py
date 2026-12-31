class priority_queue:
    def __init__(self):
        self.book = []

    def enqueue(self):
        acc_no = int(input("Enter the accession number for book:"))
        title = input("Enter the title of book:")
        author = input("Enter the author of book:")
        priority = int(input("Enter the priority(1.high,2.medium,3.low)"))

        book = {
            "acc_no":acc_no,
            "title":title,
            "author":author,
            "priority":priority
        }
        self.book.append(book)
        self.book.sort(key=lambda x: x["priority"])


        
 
    
