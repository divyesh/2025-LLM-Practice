FROM python:3.9-slim

WORKDIR /app

COPY fs2.py .
COPY requirements.txt .
COPY .env .

RUN pip install -r requirements.txt

CMD ["python", "fs.py"]