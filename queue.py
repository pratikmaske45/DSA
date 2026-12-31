# class Node:
#     def __init__(self,value):
#         self.data = value
#         self.next = None

# class queue:
#     def __init__(self):
#         self.front = self.rear = None
#     def enqueue(self, new_node):
#         if self.rear:
#             self.rear.next = new_node
#             self.rear = new_node
#         else:
#             self.front = self.rear = new_node

#     def dequeue(self):
#         if self.front:
#             temp = self.front 
#             self.front=self.front.next
#             if self.front == None:
#                 self.rear = None 
#             temp = None 
#         else:
#             print("Queue is empty:")
#     def print(self):
#         temp = self.front
#         while temp:
#             print(temp.data, end = "  ")
#             temp = temp.next 
#         print()
# qu = queue()
# qu.enqueue(Node(10))
# qu.enqueue(Node(67))
# qu.enqueue(Node(55))
# qu.enqueue(Node(100))
# qu.enqueue(Node(90))
# qu.print()
# qu.dequeue()
# qu.print()
# qu.dequeue()
# qu.dequeue()
# qu.dequeue()
# qu.dequeue()
# qu.print()
# qu.dequeue()
# qu.enqueue(Node(35))
# qu.enqueue(Node(45))
# qu.print()






# class Node:
#     def __init__(self,info,next = None):
#         self.data = info 
#         self.next = next

# class sll:
#     def __init__(self,head = None):
#         self.head = head 

#     def append(self,value):
#         temp = Node(value)
#         if self.head != None:
#             t1 = self.head
#             while(t1.next != None):
#                 t1 = t1.next 
#             t1.next = temp
#         else:
#             self.head = temp  

#     def insertatbeg(self,value):
#         temp = Node(value)
#         temp.next = self.head
#         self.head  = temp 

#     def insertatmid(self,value,x):
#             temp = Node(value)
#             t1 = self.head
#             while t1.next != None:
#                 if t1.data == x:
#                     temp.next = t1.next
#                     t1.next = temp
#                 t1 = t1.next

#     def print(self):
        
#             t1 =self.head
#             while t1.next != None:
                 
#                 print(t1.data,end = " ")
#                 t1 = t1.next
#             print( t1.data, end = " ")
        
             
#     def delete(self,value):
#         t1 = self.head 
#         prev = t1 
#         if t1.data == value:
#             self.head  = t1.next 
#         while t1.next != None:
#             if t1.data == value:
#                 prev.next = t1.next 
#                 return 
#             else:
#                 prev = t1 
#                 t1 = t1.next 
#         if t1.data == value:
#             prev.next = None 
    



         




# b1 = sll()
# b1.append(100)
# b1.append(200)
# b1.append(0)
# b1.append(300)
# b1.append(40)
# b1.append(45)
# print("singly linked list is:")
# b1.print()
# b1.insertatbeg(5)
# print("\nafter insertion at beginning:")
# b1.print()
# b1.insertatmid(18,0)
# print("\nafter insertion at middle:")
# b1.print()
# b1.delete(1000)
# print("\n list after deletion:")
# b1.print()

        
            
        
class queue:
    def __init__(self):
        self.book = []

    def enqueue(self):
        acc_no = int(input("Enter the accession number:"))
        title = input("Enter the title of book:")
        author = input("Enter the author name:")


        book = { 
            "acc_no":acc_no,
            "title":title,
            "author":author
        }          
        self.book.append(book)
        print("The book is added successfully!")


    def dequeue(self):
        if self.book == 0:
            print("The queue is empty:")
        else:
            pop = self.book.pop(0)
            print("Book is deleted:",pop)

    def peek(self):
        if self.book == 0:
            print("The queue is empty:")
        else:
            print("The first element in queue is:",self.book[0])

    def display(self):
        if self.book == 0 :
            print("The queue is empty:")
        else:
            for book in self.book:
                print(book)

    def search(self):
        acc_no = int(input("Enter the accession number of book to find:"))
        for book in self.book:
            if book["acc_no"]== acc_no:
                print("The book is found:",book)
                return 

            print("not found:")

    def count(self):
        if self.book == 0:
            print("The queue is empty:")
        else:
            print("The number of books are:",len(self.book))


            

    
            

             
        