# ── Hugging Face Spaces compatible Dockerfile ────
FROM python:3.12-slim

# HF Spaces runs as user 1000 (non-root requirement)
RUN useradd -m -u 1000 appuser

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app source and fix ownership
COPY --chown=appuser:appuser . .

# Switch to non-root user (required by HF Spaces)
USER appuser

# HF Spaces uses port 7860
EXPOSE 7860

# Run uvicorn on port 7860
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "7860"]
