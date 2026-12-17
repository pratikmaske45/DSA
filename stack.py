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
# s1 = Stack()

# s1.push(101)
# s1.push(102)
# s1.push(103)
# s1.push(104)

# s1.display()

# s1.pop()

# s1.display()

# s1.search(102)

# s1.count()

obj = Stack()
while True:
    print("\n----- TICKET BOOKING SYSTEM -----")
    print("1. Book Ticket")
    print("2. Display Booked Tickets")
    print("3. Cancel Ticket")
    print("4. Search Ticket")
    print("5. Count Tickets")
    print("6. Exit")

    ch = int(input("Enter your choice:"))

    if ch == 1:
        ticket_id = int(input("Enter ticket id:"))
        obj.push(ticket_id)

    elif ch == 2:
        obj.display()

    elif ch == 3:
        obj.pop()

    elif ch == 4:
        ticket_id = int(input("Enter ticket to search:"))
        obj.search(ticket_id)

    elif ch == 5:
        obj.count()

    elif ch == 6:
        print("Thank you!")
        break
    else:
        print("Invalid choice, enter valid choice!")