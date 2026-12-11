# Multi-stage Dockerfile for WhatsApp AI Reply Assistant

FROM python:3.11-slim AS base

# Install system dependencies
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    unzip \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Chrome using a repository-scoped keyring (apt-key was removed in Debian 13)
RUN wget -q -O /tmp/google-chrome.asc https://dl.google.com/linux/linux_signing_key.pub \
    && gpg --dearmor -o /usr/share/keyrings/google-chrome.gpg /tmp/google-chrome.asc \
    && echo "deb [arch=amd64 signed-by=/usr/share/keyrings/google-chrome.gpg] https://dl.google.com/linux/chrome/deb/ stable main" > /etc/apt/sources.list.d/google-chrome.list \
    && apt-get update \
    && apt-get install -y --no-install-recommends google-chrome-stable \
    && rm -f /tmp/google-chrome.asc \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Ensure background-thread startup errors are immediately visible in Render logs.
ENV PYTHONUNBUFFERED=1

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p sessions/chrome_profile

# Resolve and cache a ChromeDriver matching the installed Chrome during the
# image build, so app startup does not depend on downloading a driver at runtime.
RUN python -c "import os; from webdriver_manager.chrome import ChromeDriverManager; p=ChromeDriverManager().install(); os.chmod(p, os.stat(p).st_mode | 0o111); print(p)"

# Expose port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f https://whatsappbot-kspu.onrender.com/api/health || exit 1

# Run the application
CMD ["python", "app.py"]

