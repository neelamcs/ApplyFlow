from datetime import datetime

from backend.database import SessionLocal
from backend.models import Application

demo_applications = [
    ("NovaTech", "Python Developer Intern", "Bangalore", "Applied", datetime(2026, 6, 12)),
    ("CloudNest", "Data Analyst Intern", "Remote", "Rejected", datetime(2026, 6, 24)),
    ("ByteBridge", "Software Engineer Intern", "Hyderabad", "Interview", datetime(2026, 7, 8)),
    ("PixelWorks", "Frontend Developer Intern", "Pune", "Applied", datetime(2026, 8, 5)),
    ("DataSpring", "Machine Learning Intern", "Bangalore", "Offer", datetime(2026, 8, 19)),
    ("Nexora Labs", "AI Research Intern", "Remote", "Rejected", datetime(2026, 9, 14)),
    ("Vertex Systems", "Backend Developer Intern", "Chennai", "Interview", datetime(2026, 10, 7)),
    ("BlueOrbit", "Data Science Intern", "Kolkata", "Applied", datetime(2026, 10, 22)),
    ("Aether Digital", "Python Developer Intern", "Remote", "Applied", datetime(2026, 11, 16)),
]

db = SessionLocal()

try:
    added = 0

    for company, role, location, status, applied_date in demo_applications:
        existing = db.query(Application).filter_by(
            company=company,
            role=role
        ).first()

        if existing:
            continue

        db.add(Application(
            company=company,
            role=role,
            location=location,
            status=status,
            applied_date=applied_date,
            notes="Fictional demo record for dashboard testing."
        ))
        added += 1

    db.commit()
    print(f"Successfully added {added} demo applications.")

finally:
    db.close()