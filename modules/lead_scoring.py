import csv

def score_leads(lead_file):
    total_leads = 0
    high_priority = 0

    with open(lead_file, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total_leads += 1

            score = int(row["score"])

            if score >= 80:
                high_priority += 1

    return {
        "total_leads": total_leads,
        "high_priority": high_priority
    }