from django.db import models


class Student(models.Model):
    student_id = models.AutoField(primary_key=True)
    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    patronymic = models.CharField(max_length=100, null=True, blank=True)
    phone = models.CharField(max_length=20)
    faculty = models.CharField(max_length=100)

    class Meta:
        db_table = "students"  # ключове, щоб ORM дивився на існуючу таблицю


class Subject(models.Model):
    subject_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    hours_per_semester = models.IntegerField()
    semesters_count = models.IntegerField()

    class Meta:
        db_table = "subjects"


class Exam(models.Model):
    exam_id = models.AutoField(primary_key=True)
    exam_date = models.DateField()
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, db_column='student_id')
    subject = models.ForeignKey(
        Subject, on_delete=models.CASCADE, db_column='subject_id')
    grade = models.IntegerField()

    class Meta:
        db_table = "exams"
