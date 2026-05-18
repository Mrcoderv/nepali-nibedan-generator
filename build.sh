#!/usr/bin/env bash
# exit on error
set -o errexit

echo "Installing pip requirements..."
pip install -r requirements.txt

echo "Running migrations..."
python manage.py migrate --no-input

echo "Collecting static files..."
python manage.py collectstatic --no-input

echo "Seeding the template database..."
python manage.py seed_templates

echo "Build complete successfully!"
