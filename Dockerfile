FROM python:3.10

# Устанавливаем рабочую директорию
WORKDIR /app

# Копируем зависимости
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь проект
COPY . /app/

# Открываем порт
EXPOSE 8000

# Запуск сервера
CMD ["python", "bank/manage.py", "runserver", "0.0.0.0:8000"]
