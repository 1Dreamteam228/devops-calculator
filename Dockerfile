FROM python:3.13-slim

WORKDIR /app

# Залежності окремим шаром: він не перезбирається після зміни коду
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY calculator ./calculator
COPY templates ./templates

# Версію передає GitHub Actions, її видно на сторінці та у /health
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION

# Запуск не від імені root
RUN useradd --uid 10001 --create-home appuser
USER 10001

EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
