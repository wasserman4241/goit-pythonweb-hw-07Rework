import sys
from sqlalchemy import func, desc
from db import session
from models import Student, Group, Teacher, Subject, Grade

# Налаштування кодування для Windows консолі
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except AttributeError:
        pass


def select_1():
    """Знайти 5 студентів із найбільшим середнім балом з усіх предметів."""
    return session.query(
        Student.fullname,
        func.round(func.avg(Grade.grade), 2).label("avg_grade")
    ).select_from(Grade).join(Student).group_by(Student.id).order_by(desc("avg_grade")).limit(5).all()


def select_2(subject_id: int = 1):
    """Знайти студента із найвищим середнім балом з певного предмета."""
    return session.query(
        Student.fullname,
        func.round(func.avg(Grade.grade), 2).label("avg_grade")
    ).select_from(Grade).join(Student).filter(Grade.subject_id == subject_id).group_by(Student.id).order_by(desc("avg_grade")).first()


def select_3(subject_id: int = 1):
    """Знайти середній бал у групах з певного предмета."""
    return session.query(
        Group.name,
        func.round(func.avg(Grade.grade), 2).label("avg_grade")
    ).select_from(Grade).join(Student, Grade.student_id == Student.id).join(Group, Student.group_id == Group.id).filter(Grade.subject_id == subject_id).group_by(Group.id).all()


def select_4():
    """Знайти середній бал на потоці (по всій таблиці оцінок)."""
    return session.query(
        func.round(func.avg(Grade.grade), 2).label("avg_grade")
    ).select_from(Grade).all()


def select_5(teacher_id: int = 1):
    """Знайти які курси читає певний викладач."""
    return session.query(
        Subject.name
    ).filter(Subject.teacher_id == teacher_id).all()


def select_6(group_id: int = 1):
    """Знайти список студентів у певній групі."""
    return session.query(
        Student.fullname
    ).filter(Student.group_id == group_id).all()


def select_7(group_id: int = 1, subject_id: int = 1):
    """Знайти оцінки студентів у окремій групі з певного предмета."""
    return session.query(
        Student.fullname,
        Grade.grade,
        Grade.date_received
    ).select_from(Grade).join(Student).filter(Student.group_id == group_id, Grade.subject_id == subject_id).all()


def select_8(teacher_id: int = 1):
    """Знайти середній бал, який ставить певний викладач зі своїх предметів."""
    return session.query(
        Teacher.fullname,
        func.round(func.avg(Grade.grade), 2).label("avg_grade")
    ).select_from(Grade).join(Subject).join(Teacher).filter(Teacher.id == teacher_id).group_by(Teacher.id).all()


def select_9(student_id: int = 1):
    """Знайти список курсів, які відвідує певний студент."""
    return session.query(
        Subject.name
    ).select_from(Grade).join(Subject).filter(Grade.student_id == student_id).distinct().all()


def select_10(student_id: int = 1, teacher_id: int = 1):
    """Список курсів, які певному студенту читає певний викладач."""
    return session.query(
        Subject.name
    ).select_from(Grade).join(Subject).filter(Grade.student_id == student_id, Subject.teacher_id == teacher_id).distinct().all()


if __name__ == "__main__":
    print("--- 1. Top 5 students with highest average grade ---")
    print(select_1())

    print("\n--- 2. Top student in subject_id=1 ---")
    print(select_2(1))

    print("\n--- 3. Average grade in groups for subject_id=1 ---")
    print(select_3(1))

    print("\n--- 4. Overall average grade ---")
    print(select_4())

    print("\n--- 5. Subjects taught by teacher_id=1 ---")
    print(select_5(1))

    print("\n--- 6. Students in group_id=1 ---")
    print(select_6(1)[:5], "... (showing first 5)")

    print("\n--- 7. Grades in group_id=1 for subject_id=1 ---")
    print(select_7(1, 1)[:5], "... (showing first 5)")

    print("\n--- 8. Average grade given by teacher_id=1 ---")
    print(select_8(1))

    print("\n--- 9. Subjects attended by student_id=1 ---")
    print(select_9(1))

    print("\n--- 10. Subjects taught to student_id=1 by teacher_id=1 ---")
    print(select_10(1, 1))
