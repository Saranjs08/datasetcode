import csv
import os
from app.config import CSV_PATH


def save_to_csv(jobs):
    os.makedirs("data", exist_ok=True)

    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow([
            "title", "company", "location",
            "description", "skills", "apply_link"
        ])

        for job in jobs:
            writer.writerow([
                job["title"],
                job["company"],
                job["location"],
                job["description"],
                ", ".join(job["skills"]),
                job["apply_link"]
            ])

    print("✅ CSV saved successfully!")


def load_csv_jobs():
    jobs = []

    if not os.path.exists(CSV_PATH):
        return jobs

    with open(CSV_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            jobs.append(row)

    return jobs