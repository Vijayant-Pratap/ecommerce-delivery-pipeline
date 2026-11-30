FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --default-timeout=120 --no-cache-dir --prefer-binary -r requirements.txt
COPY src/ ./src/
CMD ["python", "src/pipeline.py"]


