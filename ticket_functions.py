
from database import tickets_collection
from datetime import datetime, timezone
import uuid


# 1. CREATE TICKET
def create_ticket(name, issue, priority):
    ticket = {
        "ticket_id": "TKT-" + str(uuid.uuid4())[:8].upper(),
        "name": name,
        "issue": issue,
        "priority": priority,
        "status": "Open",
        "created_at": datetime.now(timezone.utc),
        "updated_at": datetime.now(timezone.utc)
    }

    tickets_collection.insert_one(ticket)

    return ticket


# 2. RETRIEVE TICKET
def get_ticket(ticket_id):
    ticket = tickets_collection.find_one(
        {"ticket_id": ticket_id},
        {"_id": 0}
    )

    return ticket


# 3. GET ALL TICKETS
def get_all_tickets():
    tickets = list(
        tickets_collection.find({}, {"_id": 0})
    )

    return tickets


# 4. UPDATE TICKET
def update_ticket(ticket_id, updates):

    allowed_fields = ["name", "issue", "priority", "status"]

    valid_updates = {
        key: value
        for key, value in updates.items()
        if key in allowed_fields
    }

    if not valid_updates:
        return False

    valid_priorities = ["Low", "Medium", "High"]
    valid_statuses = ["Open", "In Progress", "Resolved", "Closed"]

    if "priority" in valid_updates:
        if valid_updates["priority"] not in valid_priorities:
            return False

    if "status" in valid_updates:
        if valid_updates["status"] not in valid_statuses:
            return False

    valid_updates["updated_at"] = datetime.now(timezone.utc)

    result = tickets_collection.update_one(
        {"ticket_id": ticket_id},
        {"$set": valid_updates}
    )

    return result.modified_count > 0


# 5. TRACK TICKET STATUS
def track_ticket(ticket_id):

    ticket = tickets_collection.find_one(
        {"ticket_id": ticket_id},
        {"_id": 0, "ticket_id": 1, "status": 1}
    )

    if ticket:
        return ticket

    return None
