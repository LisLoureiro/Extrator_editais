FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# progresso e tópicos persistem em /app/data (montado como volume no compose)
VOLUME ["/app/data"]

EXPOSE 5000

CMD ["python", "app.py"]
