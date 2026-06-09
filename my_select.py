from sqlalchemy import func, desc

from database.db import SessionLocal
from database.models import Student, Subject, Grade, Teacher, Group


# 1. Знайти 5 студентів із найбільшим середнім балом з усіх предметів
def select_1(session):
    return (
        session.query(
            Student.fullname,
            func.round(func.avg(Grade.grade), 2).label("avg_grade")
        )
        .join(Grade)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .limit(5)
        .all()
    )


# 2. Знайти студента із найвищим середнім балом з певного предмета
def select_2(session, subject_id):
    return (
        session.query(
            Student.fullname,
            func.round(func.avg(Grade.grade), 2).label("avg_grade")
        )
        .join(Grade)
        .filter(Grade.subject_id == subject_id)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .first()
    )


# 3. Знайти середній бал у групах з певного предмета
def select_3(session, subject_id):
    return (
        session.query(
            Group.name,
            func.round(func.avg(Grade.grade), 2).label("avg_grade")
        )
        .select_from(Group)
        .join(Student, Student.group_id == Group.id)
        .join(Grade, Grade.student_id == Student.id)
        .filter(Grade.subject_id == subject_id)
        .group_by(Group.id, Group.name)
        .all()
    )


# 4. Знайти середній бал на потоці (по всій таблиці оцінок)
def select_4(session):
    return (
        session.query(
            func.round(func.avg(Grade.grade), 2)
        )
        .scalar()
    )


# 5. Знайти які курси читає певний викладач
def select_5(session, teacher_id):
    return (
        session.query(Subject.name)
        .filter(Subject.teacher_id == teacher_id)
        .all()
    )


# 6. Знайти список студентів у певній групі
def select_6(session, group_id):
    return (
        session.query(Student.fullname)
        .filter(Student.group_id == group_id)
        .all()
    )


# 7. Знайти оцінки студентів у окремій групі з певного предмета
def select_7(session, group_id, subject_id):
    return (
        session.query(
            Student.fullname,
            Grade.grade
        )
        .join(Grade)
        .filter(
            Student.group_id == group_id,
            Grade.subject_id == subject_id
        )
        .all()
    )


# 8. Знайти середній бал, який ставить певний викладач зі своїх предметів
def select_8(session, teacher_id):
    return (
        session.query(
            func.round(func.avg(Grade.grade), 2)
        )
        .join(Subject)
        .filter(Subject.teacher_id == teacher_id)
        .scalar()
    )


# 9. Знайти список курсів, які відвідує певний студент
def select_9(session, student_id):
    return (
        session.query(Subject.name)
        .join(Grade)
        .filter(Grade.student_id == student_id)
        .distinct()
        .all()
    )


# 10. Список курсів, які певному студенту читає певний викладач
def select_10(session, student_id, teacher_id):
    return (
        session.query(Subject.name)
        .join(Grade)
        .filter(
            Grade.student_id == student_id,
            Subject.teacher_id == teacher_id
        )
        .distinct()
        .all()
    )


# Тестування запитів
if __name__ == "__main__":
    session = SessionLocal()

    print("\n1. TOP-5 студентів:")
    print(select_1(session))

    print("\n2. Кращий студент з предмета 1:")
    print(select_2(session, 1))

    print("\n3. Середній бал груп з предмета 1:")
    print(select_3(session, 1))

    print("\n4. Загальний середній бал:")
    print(select_4(session))

    print("\n5. Предмети викладача 1:")
    print(select_5(session, 1))

    print("\n6. Студенти групи 1:")
    print(select_6(session, 1))

    print("\n7. Оцінки групи 1 з предмета 1:")
    print(select_7(session, 1, 1))

    print("\n8. Середній бал викладача 1:")
    print(select_8(session, 1))

    print("\n9. Курси студента 1:")
    print(select_9(session, 1))

    print("\n10. Курси студента 1 від викладача 1:")
    print(select_10(session, 1, 1))

    session.close()