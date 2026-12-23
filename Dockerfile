FROM python:3.15.3-slim
WORKDIR /app

COPY . .

CMD ["python", "main.py"]

