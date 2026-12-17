class Node:
    def __init__(self,info,next = None):
        self.data = info
        self.next = next 

class sll:
    def __init__(self,head = None):
        self.head = head

    def insert(self,value):
        temp = Node(value)
        if self.head != None:
            t1 = self.head
            while t1.next != None:
                t1 = t1.next
            t1.next = temp 
        else:
            self.head = temp

    def print(self):
        t1 = self.head
        while t1.next != None:
            print(t1.data , end = " ")
            t1 = t1.next 
        print(t1.data, end = " ")

    def insertatbeg(self,value):
        temp = Node(value)
         
        temp.next = self.head
        self.head = temp 

    def insertatmid(self,value,x):
        temp = Node(value)
        
        t1 = self.head
        while t1.next != None:
            if t1.data == x:
                temp.next = t1.next
                t1.next = temp
            t1 = t1.next 

    def delete(self,value):
        t1 = self.head 
        prev = t1 
        if t1.data == value:
            self.head = t1.next 
        while t1.next != None:
            if t1.data == value:
                prev.next = t1.next
                return 
            else:
                prev = t1 
                t1 = t1.next 
        if t1.data == value:
            prev.next = None 
            
        

b1 = sll()
b1.insert(8)
b1.insert(18)
b1.insert(45)
b1.insert(33)
b1.insert(93)
b1.insert(0)
print("\nlinked list is created:")
b1.print()
print("\ninsert at beg:")
b1.insertatbeg(63)
b1.print()
b1.insertatmid(99,45)
print("\ninsert at mid:")
b1.print()
print("\ndelete:")
b1.delete(0)
b1.print()
            

                


        
