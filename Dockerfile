FROM python:3.10-slim

WORKDIR /django_site

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копіюємо весь проект (django_site + app)
COPY ./django_site/app ./app/


# Копіюємо скрипт очікування БД
COPY wait_for_db.py /wait_for_db.py

# Команда запуску
CMD ["sh", "-c", "python /wait_for_db.py && python /django_site/app/init_db.py && python /django_site/app/populate_db.py && python manage.py runserver 0.0.0.0:8000"]
