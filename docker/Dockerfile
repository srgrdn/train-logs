FROM python:3.11-slim

WORKDIR /app

COPY broken_app.py /app/broken_app.py

RUN chmod +x /app/broken_app.py

CMD ["python", "/app/broken_app.py"]

