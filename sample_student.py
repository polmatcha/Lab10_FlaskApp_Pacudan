# "Try It" from step 6: add and display a sample student
import os
from app import app
from models import db, Student

os.makedirs(app.instance_path, exist_ok=True)

with app.app_context():
    db.create_all()

    # Add a new student (only once)
    if not Student.query.filter_by(email="maria@example.com").first():
        db.session.add(Student(full_name="Maria Santos", email="maria@example.com"))
        db.session.commit()

    # Fetch and display students
    for s in Student.query.all():
        print(f"{s.id}: {s.full_name} ({s.email})")
