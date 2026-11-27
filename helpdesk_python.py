import json
tickets = [
    {"ticket_id": 101, "employee": "Rahul", "department": "HR", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 6, "sla_hours": 8},
    {"ticket_id": 102, "employee": "Priya", "department": "Finance", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 30, "sla_hours": 24},
    {"ticket_id": 103, "employee": "Amit", "department": "IT", "category": "Access", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 4},
    {"ticket_id": 104, "employee": "Neha", "department": "Sales", "category": "Network", "priority": "Critical", "status": "Closed", "resolution_hours": 5, "sla_hours": 4},
    {"ticket_id": 105, "employee": "Rohan", "department": "HR", "category": "Software", "priority": "Low", "status": "Closed", "resolution_hours": 20, "sla_hours": 48},
    {"ticket_id": 106, "employee": "Anjali", "department": "Finance", "category": "Hardware", "priority": "Medium", "status": "Closed", "resolution_hours": 12, "sla_hours": 24},
    {"ticket_id": 107, "employee": "Arjun", "department": "Sales", "category": "Access", "priority": "High", "status": "Closed", "resolution_hours": 3, "sla_hours": 4},
    {"ticket_id": 108, "employee": "Meera", "department": "IT", "category": "Network", "priority": "Medium", "status": "Open", "resolution_hours": None, "sla_hours": 8},
    {"ticket_id": 109, "employee": "Kabir", "department": "Finance", "category": "Access", "priority": "Critical", "status": "Closed", "resolution_hours": 10, "sla_hours": 8},
    {"ticket_id": 110, "employee": "Isha", "department": "HR", "category": "Network", "priority": "Low", "status": "Closed", "resolution_hours": 40, "sla_hours": 48},
    {"ticket_id": 111, "employee": "Dev", "department": "IT", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 9, "sla_hours": 8},
    {"ticket_id": 112, "employee": "Sara", "department": "Sales", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 18, "sla_hours": 24},
    {"ticket_id": 113, "employee": "Nikhil", "department": "Finance", "category": "Network", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 12},
    {"ticket_id": 114, "employee": "Pooja", "department": "HR", "category": "Access", "priority": "Medium", "status": "Closed", "resolution_hours": 7, "sla_hours": 8},
    {"ticket_id": 115, "employee": "Vikram", "department": "IT", "category": "Software", "priority": "Critical", "status": "Closed", "resolution_hours": 2, "sla_hours": 4},
    {"ticket_id": 116, "employee": "Tara", "department": "Sales", "category": "Hardware", "priority": "Low", "status": "Open", "resolution_hours": None, "sla_hours": 24}
]

#Printing the all tickets
for ticket in tickets:
    print(ticket["ticket_id"])

# calculating total no of tickets
print ("Total no of Tickets:",len(tickets))

#counting open tickets and closed tickets
open_count=0
closed_count=0
for ticket in tickets:
    if ticket["status"] =="Open":
        open_count+=1
    if ticket["status"] == "Closed":
        closed_count+=1
print("count of open status:",open_count )
print("count of closed status:",closed_count)

#Counting the each priority levels
critical_count=0
low_count=0
high_count=0
medium_count=0
for ticket in tickets:
    if ticket["priority"]=="Critical":
        critical_count+=1
    elif ticket["priority"]=="Low":
        low_count+=1
    elif  ticket["priority"]=="High":
        high_count+=1
    else :
        medium_count+=1
print("count of critical priority:", critical_count)
print("count of Low Priority:", low_count)
print("count of High priority:", high_count)
print("count of Medium priority:", medium_count)

#Counting tickets by departments
hr_count = 0
finance_count = 0
it_count = 0
sales_count = 0
for ticket in tickets:
    if ticket["department"] == "HR":
        hr_count += 1
    elif ticket["department"] == "Finance":
        finance_count += 1
    elif ticket["department"] == "IT":
        it_count += 1
    elif ticket["department"] == "Sales":
        sales_count += 1
print("HR tickets:", hr_count)
print("Finance tickets:", finance_count)
print("IT tickets:", it_count)
print("Sales tickets:", sales_count)

#Counting the tickets by catagory
hardware_count = 0
software_count = 0
access_count = 0
network_count = 0
for ticket in tickets:
    if ticket["category"] == "Hardware":
        hardware_count += 1
    elif ticket["category"] == "Software":
        software_count += 1
    elif ticket["category"] == "Access":
        access_count += 1
    elif ticket["category"] == "Network":
        network_count += 1
print("Hardware tickets:", hardware_count)
print("Software tickets:", software_count)
print("Access tickets:", access_count)
print("Network tickets:", network_count)

# Calculating Avg resolution time using closed tickets
total_resolution_hours = 0
closed_ticket_count = 0
for ticket in tickets:
    if ticket["status"] == "Closed":
        total_resolution_hours += ticket["resolution_hours"]
        closed_ticket_count += 1
average_resolution_hours = total_resolution_hours / closed_ticket_count

print("Total resolution hours:", total_resolution_hours)
print("Closed ticket count:", closed_ticket_count)
print("Average resolution hours:", average_resolution_hours)

# Closed tickets that breached the SLA
sla_breach_count = 0
for ticket in tickets:
    if ticket["status"] == "Closed" and ticket["resolution_hours"] > ticket["sla_hours"]:
        sla_breach_count += 1

print("Count of SLA breaches:", sla_breach_count)

#Displaying Employee name and Ticket id for every Critical ticket
print("Critical Priority Tickets:")

for ticket in tickets:
    if ticket["priority"] == "Critical":
        print(ticket["employee"], "-", ticket["ticket_id"])

# careating a function countimng the status
def count_by_status(tickets, status):
    count = 0

    for ticket in tickets:
        if ticket["status"] == status:
            count += 1

    return count
print("Open tickets:", count_by_status(tickets, "Open"))
print("Closed tickets:", count_by_status(tickets, "Closed"))

#Returning the list of ticketsIDS that breached the SLA
def get_sla_breaches(tickets):
    breached_tickets = []

    for ticket in tickets:
        if ticket["status"] == "Closed" and ticket["resolution_hours"] > ticket["sla_hours"]:
            breached_tickets.append(ticket["ticket_id"])

    return breached_tickets
sla_breaches = get_sla_breaches(tickets)

print("SLA Breach Ticket IDs:", sla_breaches)

#no of tickets belongs to each department
def department_summary(tickets):
    summary = {}

    for ticket in tickets:
        department = ticket["department"]

        if department not in summary:
            summary[department] = 0

        summary[department] += 1

    return summary
dept_report = department_summary(tickets)

print("Department Summary:", dept_report)

# Handling Invalid status
status = "Pending"

if status not in ["Open", "Closed"]:
    print("Invalid status entered:", status)
else:
    print("Ticket count:", count_by_status(tickets, status))

#Dictionary
report = {
    "total_tickets": len(tickets),
    "open_tickets": count_by_status(tickets, "Open"),
    "closed_tickets": count_by_status(tickets, "Closed"),
    "sla_breaches": len(get_sla_breaches(tickets)),
    "average_resolution_hours": average_resolution_hours
}

print("Final Helpdesk Report:")
print(report)

#Converting the Dictionary report in to Json
json_report = json.dumps(report, indent=4)

print("Final JSON Report:")
print(json_report)