import json
from pathlib import Path
from datetime import datetime

from modules.log_monitor import analyze_logs
from modules.ticket_analyzer import analyze_tickets
from modules.lead_scoring import score_leads

with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

report_folder = config["report_folder"]
report_name = config["report_name"]

Path(report_folder).mkdir(exist_ok=True)

generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

log_summary = analyze_logs("logs/system.log")
ticket_summary = analyze_tickets("tickets/tickets.csv")
lead_summary = score_leads("leads/leads.csv")

print("AI Business Operations Suite")
print("============================")

print("\nLOG MONITORING")
print("--------------")

print(f"Errors: {log_summary['errors']}")
print(f"Warnings: {log_summary['warnings']}")
print(f"Info Messages: {log_summary['info']}")

print("\nSUPPORT TICKETS")
print("---------------")

print(f"Total Tickets: {ticket_summary['total_tickets']}")

print("\nLEAD SCORING")
print("------------")

print(f"Total Leads: {lead_summary['total_leads']}")
print(f"High Priority Leads: {lead_summary['high_priority']}")

print(f"\nGenerated At: {generated_at}")

business_report = f"""AI Business Operations Report

Generated At: {generated_at}

==============================
LOG MONITORING
==============================

Errors: {log_summary['errors']}
Warnings: {log_summary['warnings']}
Info Messages: {log_summary['info']}

==============================
SUPPORT TICKETS
==============================

Total Tickets: {ticket_summary['total_tickets']}

==============================
LEAD SCORING
==============================

Total Leads: {lead_summary['total_leads']}
High Priority Leads: {lead_summary['high_priority']}
"""

report_file = Path(report_folder) / report_name

with open(report_file, "w", encoding="utf-8") as file:
    file.write(business_report)

print(f"\nBusiness operations report generated: {report_file}")
