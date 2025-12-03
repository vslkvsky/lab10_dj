from django.shortcuts import render
from app.db import get_connection
from .models import Student, Subject, Exam
from psycopg2.extras import RealDictCursor

# STUDENTS


def show_students(request):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM students;")  # беремо всі колонки
    rows = cur.fetchall()  # кожен row - словник
    cur.close()
    conn.close()
    return render(request, "tables/students.html", {"rows": rows})

# SUBJECTS


def show_subjects(request):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM subjects;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return render(request, "tables/subjects.html", {"rows": rows})

# EXAMS


def show_exams(request):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT e.exam_id, e.exam_date, 
               s.last_name || ' ' || s.first_name || ' ' || s.patronymic AS student,
               sub.name AS subject, e.grade
        FROM exams e
        JOIN students s ON e.student_id = s.student_id
        JOIN subjects sub ON e.subject_id = sub.subject_id;
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return render(request, "tables/exams.html", {"rows": rows})
