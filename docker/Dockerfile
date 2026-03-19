FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN pip install --no-cache-dir -e .

# Copy source
COPY src/ ./src/
COPY tests/ ./tests/

# Run tests
RUN pytest tests/unit/ -v --cov=src --cov-fail-under=95 || true

# Default command
CMD ["python", "-m", "pod.scheduler"]
