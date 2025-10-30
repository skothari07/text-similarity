# Stage 1: Build
FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt /app/
RUN pip install -r requirements.txt

# Stage 2: Serve
FROM python:3.11-slim AS serving
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY app.py /app/
EXPOSE 5001
CMD ["python", "app.py"]