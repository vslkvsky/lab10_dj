from django.contrib import admin
from .models import Student, Subject, Exam


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['student_id', 'last_name', 'first_name',
                    'patronymic', 'phone', 'faculty']
    list_filter = ['faculty']


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['subject_id', 'name',
                    'hours_per_semester', 'semesters_count']
    list_filter = ['name']


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ['exam_id', 'exam_date',
                    'student_id', 'subject_id', 'grade']
    list_filter = ['exam_date', 'grade']
