#!/bin/bash
# Setup script for local development

set -e

echo "Setting up RAG AI Platform..."

# Copy env file
if [ ! -f .env ]; then
  cp .env.example .env
  echo ".env created from .env.example — fill in your secrets before running."
fi

# Build all services
docker compose build

echo "Setup complete. Run 'docker compose up' to start all services."
