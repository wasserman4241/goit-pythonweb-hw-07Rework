from datetime import datetime, timedelta
import random
from faker import Faker
from db import session
from models import Group, Student, Teacher, Subject, Grade

fake = Faker("uk_UA")


def seed_db():
    # Очищення існуючих даних
    session.query(Grade).delete()
    session.query(Student).delete()
    session.query(Subject).delete()
    session.query(Teacher).delete()
    session.query(Group).delete()
    session.commit()

    # 1. Створення 3-х груп
    group_names = ["Група А-1", "Група Б-2", "Група В-3"]
    groups = [Group(name=name) for name in group_names]
    session.add_all(groups)
    session.commit()

    # 2. Створення 4-х викладачів
    teachers = [Teacher(fullname=fake.name()) for _ in range(4)]
    session.add_all(teachers)
    session.commit()

    # 3. Створення 6 предметів (з прив'язкою до викладачів)
    subject_names = [
        "Вища математика",
        "Фізика",
        "Програмування на Python",
        "Бази даних",
        "Веб-розробка",
        "Алгоритми та структури даних"
    ]
    subjects = []
    for i, name in enumerate(subject_names):
        teacher = teachers[i % len(teachers)]
        subject = Subject(name=name, teacher=teacher)
        subjects.append(subject)
    session.add_all(subjects)
    session.commit()

    # 4. Створення 40 студентів (розподілених по групах)
    students = []
    for i in range(40):
        group = groups[i % len(groups)]
        student = Student(fullname=fake.name(), group=group)
        students.append(student)
    session.add_all(students)
    session.commit()

    # 5. Створення до 20 оцінок у кожного студента з усіх предметів
    start_date = datetime.now().date() - timedelta(days=120)
    grades = []

    for student in students:
        num_grades = random.randint(15, 20)
        for _ in range(num_grades):
            subject = random.choice(subjects)
            grade_val = random.randint(60, 100)
            random_days = random.randint(0, 120)
            grade_date = start_date + timedelta(days=random_days)

            grade = Grade(
                student=student,
                subject=subject,
                grade=grade_val,
                date_received=grade_date
            )
            grades.append(grade)

    session.add_all(grades)
    session.commit()

    print(f"[+] Database seeded successfully with {len(groups)} groups, {len(teachers)} teachers, {len(subjects)} subjects, {len(students)} students, and {len(grades)} grades.")


if __name__ == "__main__":
    seed_db()
