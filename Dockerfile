# 1. Start with a lightweight Python image
FROM python:3.15-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy dependency definitions first
COPY requirements.txt .

# 4. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Create an unprivileged user
RUN groupadd --system appgroup && \
    useradd --system --gid appgroup --create-home appuser

# 6. Copy application source
COPY --chown=appuser:appgroup main.py .

# 7. Run as non-root
USER appuser

# 8. Document the application port
EXPOSE 8000

# 9. Add a health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)"

# 10. Start FastAPI using Uvicorn
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]