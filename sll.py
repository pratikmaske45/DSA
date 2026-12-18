class Node:
    def __init__(self,info,next = None):
        self.data = info
        self.next = next

class sll:
    def __init__(self, head = None):
        self.head = head 

    def append(self,value):
        temp = Node(value)
         
        if self.head != None:
            t1 = self.head
            while t1.next != None:
                t1 = t1.next
            t1.next = temp 
        else:
            self.head = temp 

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


    def print(self):

        t1 = self.head 
        while t1.next != None:
            print(t1.data,end = " ")
            t1= t1.next 
        print(t1.data,end = " ")


b1 = sll()
b1.append(100)
b1.append(90)
b1.append(10)
b1.append(45)
b1.append(0)
b1.append(300)
print("\nlinked list")
b1.print()
b1.insertatbeg(5)
print("\ninsertion at beg:")
b1.print()
b1.insertatmid(55,45)
print("\ninsert at mid:")
b1.print()
b1.delete(10)
print("\ndelete:")
b1.print()




class node:
    def __init__(self,p_id,p_name,quantity,price):
        self.p_id = p_id
        self.p_name = p_name
        self.quantity = quantity
        self.price = price
        self.next = None 

class sll:
    def __init__(self):
        self.head = None                                                         

    def add_product(self,p_id,p_name,quantity,price):
        new_node = node(p_id,p_name,quantity,price)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head 
            while temp.next != None:
                temp = temp.next 

            temp.next = new_node 
        print("Product added successfully!") 

    def display(self):
        temp = self.head 
        if temp is None:
            print("List is empty:")
            return 
        while temp is not None:
            print("ID:", temp.p_id)
            print("Name:", temp.p_name)
            print("Quantity:", temp.quantity)
            print("Price:", temp.price)
            print("----------------")

            temp = temp.next
        
    def search(self,p_id):
        temp = self.head
        while temp is not None:
            if temp.p_id == p_id:
                print("The product is found:")
                print("Product ID:",temp.p_id)
                print("Product Name:",temp.p_name)
                
                return 
            temp = temp.next
        print("Product not found:")
            
    def update_quantity(self,p_id,quantity):
        temp = self.head 

        while temp is not None:
            if temp.p_id == p_id:
                temp.quantity = quantity 
                print("Quantity updated:")
                return 
            temp = temp.next 
        print("Product not found:")

    def low_quantity(self,limit):
            temp = self.head 
            while temp is not None:
                if temp.quantity <= limit:
                    print("product with low quality:")
                    print("id:",temp.pid)
                    print("Name:",temp.pname)
                    print("quantity:",temp.quantity)
                    
                temp = temp.next 
                

l1 = sll()
l1.add_product(101,"Shirt",10,500)
l1.add_product(102, "Jeans", 5, 1000)
l1.add_product(103, "Shoes", 2, 2000)
l1.add_product(104, "Tshirt", 15, 300)
l1.display()
l1.search(102)

l1.update_quantity(102,20)
l1.display()



class Node:
    def __init__(self,pid,pname,quantity,price):
        self.pid = pid
        self.pname = pname
        self.quantity = quantity
        self.price = price
        self.next = None 

class ll:
    def __init__(self):
        self.head = None

    def add_product(self,pid,pname,quantity,price):
        new_node = Node(pid,pname,quantity,price)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head 
            while temp.next != None:
                temp = temp.next 
            temp.next = new_node
        print("product added:")

    def display(self):
        temp = self.head
        if temp is None:
            return
        while temp is not None:
            print("ID",temp.pid)
            print("name",temp.pname)
            print("quantity",temp.quantity)
            print("price",temp.price)
            print("------------------")
            temp = temp.next 
            

    def search(self,pid):
        temp = self.head
        while temp is not None:
            if temp.pid == pid:
                print("found:")
                print("ID:",temp.pid)
                print("Name:",temp.pname)
                return 
            temp = temp.next 
        print("Not found")
    
    def update(self,pid,quantity):
        temp = self.head 
        while temp is not None:
            if temp.pid == pid:
                temp.quantity = quantity
                print("updated successfully:")
                return 
                print("ID",temp.pid)
                print("name:",temp.pname)
                print("quantity:",temp.quantity)
                print("price:",temp.price)
            temp = temp.next 
            print("Not found:")

    def low_quantity(self,limit):
        temp = self.head 
        while temp is not None:
            if temp.quantity <= limit:
                print("Product with low quantity:")
                print("Name:",temp.pname)
                print("quantity:",temp.quantity)

            temp = temp.next 
    
    def highest_price(self):
        temp = self.head 
        highest = 0 
        while temp is not None:
            if temp.price > highest:
                highest = temp.price 
                
                
            temp = temp.next 
        print("Highest price:",highest)

    def delete(self,pid):
        temp = self.head 
        prev = None
        
        while temp is not None:
            if temp.pid == pid:
                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next
                    print("the product is deleted:")
                    return 
            prev = temp 
            temp = temp.next 

             




s = ll()
s.add_product(1,"shirt",20,1900)
s.add_product(2,"Jeans",10,1000)
s.add_product(3,"Jacket",5,1500)
s.add_product(4,"Boots",30,2900)
s.display()
s.update(2,10)
s.display()
s.search(3)
s.low_quantity(15)
s.highest_price()
s.delete(2)
s.display()

