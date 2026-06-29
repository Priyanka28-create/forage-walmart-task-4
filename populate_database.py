import sqlite3
import csv

conn = sqlite3.connect("shipment_database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS shipments (
    shipment_identifier TEXT,
    origin_warehouse TEXT,
    destination_store TEXT,
    driver_identifier TEXT
)
""")

with open("spreadsheet_0.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        cursor.execute(
            "INSERT INTO shipments VALUES (?, ?, ?, ?)",
            row
        )

conn.commit()
conn.close()

print("Database populated successfully!")