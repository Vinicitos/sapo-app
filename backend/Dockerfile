FROM python:3.13-slim
WORKDIR /app
COPY pyproject.toml .
COPY requirements.lock .
RUN pip install --no-cache-dir -r requirements.lock
COPY app app
RUN pip install --no-cache-dir --no-deps ".[dev]"
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
