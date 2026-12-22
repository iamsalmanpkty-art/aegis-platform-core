FROM python:3.12-slim

# Python configuration
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Application directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Create a non-root user
RUN useradd --create-home --uid 10001 appuser

# Run application without root privileges
USER appuser

# Application port
EXPOSE 5000

# Start Flask using Gunicorn
CMD ["gunicorn", "--workers", "1", "--bind", "0.0.0.0:5000", "main:app"]
