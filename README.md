# Dhruv Assignment 2 - Containerized Flask Web Application

**Author:** Dhruv Patel  
**Student ID:** 9062297  
**Subject:** Assignment 2 - Container and Orchestration



## Project Overview

This project is a web application built with Flask, which is backed by MySQL and is all put together in Docker containers and the Docker Compose system. It has optional horizontal scalability of application instances, and provision of reverse proxy configuration, which in essence enables a strong structure in deploying the contemporary web applications effectively.



## Prerequisites

Before running the project, ensure the following are installed on your system:

Docker & Docker Compose installed

Python 3.11+ (for local testing)

MySQL container (comes with Docker Compose)

## Project Structure
app : 
main.py # Flask application
requirements.txt # Python dependencies
entrypoint.sh # Entry point for Docker container

db:
init.sql # Database initialization script

nginx:
nginx.conf # Reverse proxy configuration

docker-compose.yml # Docker Compose setup

Dockerfile # Flask app Dockerfile

## Build and Start Containers : 
docker-compose up -d --build

## Docker Configuration Explanation
Dockerfile

Base Image: python:3.11-slim

Installed Packages: netcat-openbsd for health checks

App User: Created for security, avoids running container as root

Dependencies: Installed via requirements.txt including cryptography

## Entrypoint: 
entrypoint.sh ensures the app waits for MySQL before starting

## docker-compose.yml

db: MySQL container with init script to create the users table

web: Flask app container connected to MySQL

proxy: Nginx reverse proxy to load balance requests across multiple Flask containers

Volumes: Persist database and web logs

Networks: Custom bridge network for container communication

Healthchecks: Ensure MySQL and Flask are running before dependent containers start

## Scaling and Load Balancing :
Multiple Flask web containers can be run using: docker-compose up -d --scale web=2

Nginx is a reverse proxy and also balances the traffic among the web containers.

## Create a User

Invoke-RestMethod -Uri http://localhost:8000/user -Method POST -Body (@{first_name="Dhruv";last_name="Patel"} | ConvertTo-Json) -ContentType "application/json"

## Get User Details
In browser, http://localhost:8000/user/<user_id>

## Health Check
After running the app. in browser go to http://localhost:8000/user/health

