FROM python:3.12-slim

# Установка системных зависимостей
RUN apt-get update && apt-get install -y curl build-essential git ffmpeg && apt-get clean

# Установка Poetry
RUN curl -sSL https://install.python-poetry.org | python3 -
ENV PATH="/root/.local/bin:$PATH"

WORKDIR /app

# Копируем только зависимости
COPY pyproject.toml poetry.lock ./

# Отключаем виртуальные окружения и устанавливаем зависимости
RUN poetry config virtualenvs.create false && poetry install --no-root --no-interaction --no-ansi


# Копируем весь проект
COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
