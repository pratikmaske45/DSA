class Node:
    def __init__(self,data):
        self.left = None
        self.data = data
        self.right = None

class bst:
    cnt = 0 
    def __init__(self):
        self.root =None 

    def insert(self,new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root 
            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return 
                    else:
                        temp = temp.left
                else:
                    if temp.right is None:
                        temp.right = new_node
                        return 
                    else:
                        temp = temp.right
                       
    def inorder(self,rt):
        if rt is None:
            return 
        self.inorder(rt.left)
        print(rt.data , end = " ")
        self.inorder(rt.right)

    def findminmax(self,rt):
        temp = rt 
        while temp.left is not None:
            temp = temp.left
        print("\nmin:",temp.data)
        temp =rt
        while temp.right is not None:
            temp = temp.right
        print("max:",temp.data)

    def fifty(self,rt):
        if rt is None:
            return 
        else:
            if rt.data > 50:
                self.cnt += 1
        self.fifty(rt.left)
        self.fifty(rt.right)

    def search(self,key):
        temp = self.root 
        while temp is not None:
            if temp.data == key:
                return True
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right

    def sum (self,rt):
        if rt is None:
            return 0
        else:
            return rt.data + self.sum(rt.left) + self.sum(rt.right)

    def count(self,rt):
        if rt is None:
            return 
        else:
            self.count(rt.left)
            self.cnt += 1
            self.count(rt.right)

b1 = bst()
print("Scores inserted:")
scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]
for i in scores:
    b1.insert(Node(i))

print("ascending order:")
b1.inorder(b1.root)

b1.findminmax(b1.root)


b1.fifty(b1.root)
print("greater than 50:",b1.cnt)

if b1.search(45):
    print("found")
else:
    print("not found")

b1.cnt = 0 
total = b1.sum(b1.root)
count = b1.count(b1.root)

avg = total / b1.cnt
print("average:",avg)




class Stack:
    def __init__(self):
        self.s = []

    # 1. Book ticket (Push)
    def push(self, ticket_id):
        self.s.append(ticket_id)
        print("Ticket booked:", ticket_id)

    # 2. Display booked tickets
    def display(self):
        if len(self.s) == 0:
            print("No booked tickets")
        else:
            print("Booked tickets:", self.s)

    # 3 and 4. Cancel ticket (Pop)
    def pop(self):
        if len(self.s) == 0:
            print("No tickets to cancel")
        else:
            cancelled = self.s.pop()
            print("Cancelled ticket ID:", cancelled)

    # 5. Search ticket
    def search(self, ticket_id):
        if ticket_id in self.s:
            print("Ticket found:", ticket_id)
        else:
            print("Ticket not found")

    # 6. Count tickets
    def count(self):
        print("Total booked tickets:", len(self.s))


# Main program
s1 = Stack()

s1.push(101)
s1.push(102)
s1.push(103)
s1.push(104)

s1.display()

s1.pop()

s1.display()

s1.search(102)

s1.count()




class Patient:
    def __init__(self, pid, name, priority):
        self.pid = pid
        self.name = name
        self.priority = priority


class PriorityQueue:
    def __init__(self):
        self.pq = []

    # 1. Add Patient (Enqueue)
    def enqueue(self, pid, name, priority):
        new_patient = Patient(pid, name, priority)
        self.pq.append(new_patient)
        print("Patient added successfully")

    # 2. Display Next Patient
    def display_next(self):
        if len(self.pq) == 0:
            print("No patients waiting")
            return

        next_patient = min(self.pq, key=lambda p: p.priority)

        print("Next patient to be treated:")
        print("ID:", next_patient.pid)
        print("Name:", next_patient.name)
        print("Priority:", next_patient.priority)

    # 3. Remove Patient (Dequeue)
    def dequeue(self):
        if len(self.pq) == 0:
            print("No patients to remove")
            return

        next_patient = min(self.pq, key=lambda p: p.priority)
        self.pq.remove(next_patient)

        print("Patient treated and removed:", next_patient.name)

    # 4. Display All Patients in Priority Order
    def display_all(self):
        if len(self.pq) == 0:
            print("No patients waiting")
            return

        sorted_patients = sorted(self.pq, key=lambda p: p.priority)

        print("Patients in priority order:")
        for p in sorted_patients:
            print("ID:", p.pid, "| Name:", p.name,
                  "| Priority:", p.priority)


# Main Program
q = PriorityQueue()

q.enqueue(101, "Rahul", 3)
q.enqueue(102, "Amit", 1)
q.enqueue(103, "Sneha", 2)
q.enqueue(104, "Priya", 1)

q.display_all()

q.display_next()

q.dequeue()

q.display_all()