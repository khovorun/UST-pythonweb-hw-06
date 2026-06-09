import random

from faker import Faker

from database.db import SessionLocal
from database.models import Group, Teacher, Student, Subject, Grade

fake = Faker()

session = SessionLocal()

# Groups
groups = [Group(name=f"Group-{i}") for i in range(1, 4)]
session.add_all(groups)

# Teachers
teachers = [Teacher(fullname=fake.name()) for _ in range(5)]
session.add_all(teachers)

session.commit()

# Subjects
subjects = [
    Subject(
        name=f"Subject-{i}",
        teacher=random.choice(teachers)
    )
    for i in range(1, 9)
]

session.add_all(subjects)
session.commit()

# Students
students = [
    Student(
        fullname=fake.name(),
        group=random.choice(groups)
    )
    for _ in range(40)
]

session.add_all(students)
session.commit()

# Grades
for student in students:
    for _ in range(random.randint(10, 20)):
        grade = Grade(
            grade=random.randint(60, 100),
            student=student,
            subject=random.choice(subjects),
            date_received=fake.date_time_this_year()
        )

        session.add(grade)

session.commit()
session.close()

print("Database seeded successfully!")
