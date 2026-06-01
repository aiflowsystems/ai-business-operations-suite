import csv

def analyze_tickets(ticket_file):
    total_tickets = 0

    with open(ticket_file, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total_tickets += 1

    return {
        "total_tickets": total_tickets
    }