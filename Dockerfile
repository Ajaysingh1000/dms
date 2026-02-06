FROM python:3.12-slim

# -------------------------
# Environment settings
# -------------------------
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# -------------------------
# System dependencies
# -------------------------
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# -------------------------
# Working directory
# -------------------------
WORKDIR /dms-backend

# -------------------------
# Install Python dependencies
# -------------------------
COPY requirements.txt .
RUN pip install --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# -------------------------
# Copy project files
# -------------------------
COPY . .

# -------------------------
# Make prod.sh executable
# -------------------------
RUN chmod +x ./.scripts/prod.sh

# -------------------------
# Entrypoint
# -------------------------
ENTRYPOINT ["sh", "./.scripts/prod.sh"]
