FROM python:3.10

# Рабочая директория внутри контейнера
WORKDIR /app

# Копируем зависимости и устанавливаем их
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь проект
COPY . .

# Запуск Django сервера
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
