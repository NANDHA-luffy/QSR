
FROM  python:3.15.3-slim

WORKDIR /app

COPY . .

ENV PYTHONUNBUFFERED=1

CMD ["python", "main.py"]
