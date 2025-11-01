# import_items.py
import csv
from database import SessionLocal
from models import Item, Subject

db = SessionLocal()

with open("data/items.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        subject_code = row["subject_area"].strip()  # e.g. "eng_items"
        no_butir = row["No_Butir_Soal"].strip()

        # Find the subject ID using the code
        subject = db.query(Subject).filter_by(code=subject_code).first()
        if not subject:
            print(f"Subject '{subject_code}' not found, skipping item {no_butir}")
            continue

        # Skip duplicates within the same subject
        existing = (
            db.query(Item)
            .filter_by(subject_id=subject.id, no_butir_soal=no_butir)
            .first()
        )
        if existing:
            print(f"Duplicate item {no_butir} in subject {subject_code}, skipping")
            continue

        item = Item(
            no_butir_soal=no_butir,
            subject_id=subject.id,
            difficulty=float(row["difficulty"]),
            discrimination=float(row["discrimination"]),
        )
        db.add(item)
        print(f"Added {no_butir} to subject {subject.name}")

db.commit()
db.close()