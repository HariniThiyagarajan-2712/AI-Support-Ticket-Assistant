
from ticket_functions import (
    create_ticket,
    get_ticket,
    get_all_tickets,
    update_ticket,
    track_ticket
)

# Create ticket
ticket = create_ticket(
    "Harini",
    "Laptop is not working",
    "High"
)

print("\nTicket Created:")
print(ticket)

# Retrieve ticket
ticket_id = ticket["ticket_id"]

print("\nRetrieve Ticket:")
print(get_ticket(ticket_id))

# Update ticket
update_ticket(ticket_id, {
    "status": "In Progress"
})

print("\nUpdated Ticket:")
print(get_ticket(ticket_id))

# Track status
print("\nTicket Status:")
print(track_ticket(ticket_id))

# Display all tickets
print("\nAll Tickets:")
print(get_all_tickets())
