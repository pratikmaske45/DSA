class Node:
    def __init__(self,pid,pname,quantity,price):
        self.pid = pid
        self.pname = pname
        self.quantity = quantity
        self.price = price
        self.next = None

class sll:
    def __init__(self):
        self.head = None 

    def add_product(self,pid,pname,quantity,price):
        new_node = Node(pid,pname,quantity,price)
        if self.head is  None:
            self.head = new_node 
        else:
            temp = self.head 
            while temp.next != None:
                temp = temp.next
            temp.next = new_node 
        print("Product added:")

    def display(self):
        if self.head is None:
            return 
        else:
            temp = self.head 
            while temp is not None:
                print("id",temp.pid)
                print("Name:", temp.pname)
                print("Quantity:", temp.quantity)
                print("Price:", temp.price)
                print("----------------")
                temp = temp.next 

    def search(self,pid):
        temp = self.head
        while temp is not None:
            if temp.pid == pid:
                print("prdocut found")
                return 
            temp = temp.next 

    def update(self,pid,quantity):
        temp = self.head
        while temp is not None:
            if temp.pid == pid:
                temp.quantity = quantity
                print("quantity updated:")
                return 
            temp = temp.next 

    def delete(self,pid):
        temp = self.head 
        prev = None 
        while temp is not None:
            if temp.pid ==pid:
                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next 
                    
                    print("the product is deleted:")
                    return 
            prev = temp 
            temp = temp.next 

    def highest(self):
        temp = self.head
        highest = 0 
        while temp is not None:
            if temp.price > highest:
                highest = temp.price
            temp = temp.next
        print("highest:",highest)

    def low(self,limit):
        temp = self.head
        while temp is not None:
            if temp.quantity <= limit:
                print("low quantity:")
                print("name:",temp.pname)
                print("quantity",temp.quantity)
            temp = temp.next
        
l1= sll()
l1.add_product(101, "Shirt",10,1000)
l1.add_product(102, "Jeans", 5, 1000)
l1.add_product(103, "Shoes", 20, 2000)
l1.add_product(104, "Tshirt", 15, 300)
l1.display()

l1.search(101)
l1.update(101,20)
l1.display()
print("the product is deleted:")
l1.delete(101)
l1.display()

l1.highest()
l1.low(10)