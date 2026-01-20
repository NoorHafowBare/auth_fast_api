#!/bin/bash

# Exit on error
set -e

echo "🚀 Starting backend setup..."

# Check if python3 is installed
if ! command -v python3 &> /dev/null
then
    echo "❌ python3 could not be found. Please install it."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install requirements
echo "📥 Installing dependencies from requirements.txt..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env if it doesn't exist
if [ ! -f ".env" ]; then
    echo "📝 Creating .env from template..."
    cat <<EOT > .env
# Application
APP_NAME=Auth API
DEBUG=True

# Database
DB_HOST=localhost
DB_PORT=5432
DB_NAME=auth_db
DB_USER=$(whoami)
DB_PASSWORD=

# Security
JWT_SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_urlsafe(32))")
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=30
EOT
    echo "⚠️  Please update your .env with correct database credentials."
fi

echo "✅ Backend setup complete!"
echo "👉 To start the server, run: source venv/bin/activate && python3 -m app.main"
