FROM python:3.11-slim

WORKDIR /app
COPY ./app.py /app/app.py
RUN pip install --no-cache-dir fastapi uvicorn

EXPOSE 5000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "5000"]