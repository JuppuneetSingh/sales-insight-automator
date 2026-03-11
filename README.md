# Sales Insight Automator

An AI-powered system that analyzes sales data and sends automated insights via email.

## Project Overview

Sales Insight Automator allows users to upload a CSV sales dataset.
The system analyzes the data using AI and sends a summarized report to the provided email address.

The project demonstrates a **full-stack AI cloud application** with:

* Frontend interface for uploading data
* Backend API for processing files
* AI-powered analysis
* Automated email delivery
* Containerized deployment

---

# Architecture

The system consists of the following components:

### Frontend

React application that allows users to:

* Upload CSV files
* Enter email address
* Submit data for analysis

### Backend

FastAPI backend that:

* Receives uploaded files
* Processes sales data using pandas
* Generates insights using Gemini AI
* Sends results via SMTP email

### AI Engine

Google Gemini API is used to generate meaningful insights from the dataset.

### Email Service

SMTP is used to send the generated report to the user.

### Containerization

Docker and Docker Compose are used to containerize the application.

---

# Tech Stack

Frontend
React + Vite

Backend
FastAPI (Python)

AI
Google Gemini API

Email Service
SMTP (Gmail)

Containerization
Docker + Docker Compose

Deployment
Frontend → Vercel
Backend → Render

---

# Running the Project Locally

Clone the repository:

git clone https://github.com/JuppuneetSingh/sales-insight-automator.git

Move into the project folder:

cd sales-insight-automator

Run the system using Docker:

docker-compose up --build

The application will start and services will be available locally.

Frontend:
http://localhost:5173

Backend API:
http://localhost:8000

API Documentation:
http://localhost:8000/docs

---

# Security Measures

The system implements basic security practices:

File Validation
Only CSV files are accepted for upload.

Environment Variables
Sensitive credentials such as API keys and email passwords are stored using environment variables.

Input Sanitization
User inputs are validated before processing.

---

# API Documentation

FastAPI automatically generates interactive API documentation.

Swagger Docs:

/docs

Users can test the API endpoints directly through the browser.

---

# Deployment

Frontend Deployment
Vercel

Backend Deployment
Render

Frontend URL:
https://sales-insight-automator-eight.vercel.app/

Backend Swagger Docs:
https://sales-insight-automator-e3ia.onrender.com/docs

---

# Repository

GitHub Repository:
https://github.com/JuppuneetSingh/sales-insight-automator

---

# Author

Juppuneet Singh
