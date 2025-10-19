#!/bin/bash
set -e

echo "Starting Flask web application..."

# Wait for MySQL to be ready before running the app
echo "Waiting for MySQL to be ready..."
until nc -z -v -w30 db 3306
do
  echo "Waiting for database connection..."
  sleep 5
done

echo "Database is up! Starting the app..."

# Run the main Python application
python main.py
