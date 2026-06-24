
# attendees = []
attendees = ["name", "joy"]  # This will print the ticket output as 2 cause there is an existing entry in the list.

name = input("Welcome to the Career Fair! \n Enter your name: ")
course = input("Enter your course: ")
mode = input("Enter mode of learning (part-time/full-time): ")


attendees.append(name)

ticket_number = len(attendees)

print(f"Thanks for signing up! Ticket No: {ticket_number}  \nName: {name}  \nCourse: {course} - {mode}")