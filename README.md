# Simple Text Similarity Checker - Setup and Usage

## Project Overview

A web application that compares two text inputs and calculates similarity scores using machine learning algorithms (TF-IDF and Cosine Similarity). Built with React (frontend) and Flask (backend), fully containerized using Docker.

---

## Prerequisites

Before running this project, ensure you have Docker Desktop (version 20.x or higher) installed.

### Verify Installation

```bash
# Check Docker is installed
docker --version

# Check Docker Compose is installed
docker-compose --version
```

---

## Project Structure

```
text-similarity/
├── backend/
│   ├── app.py                 # Flask API with ML
│   ├── requirements.txt       # Python dependencies
│   ├── Dockerfile            # Backend container
├── frontend/
│   ├── src/
│   │   ├── App.jsx           # Main React component
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json          # Node dependencies
│   ├── vite.config.js
│   ├── Dockerfile            # Frontend container
├── docker-compose.yml        # Multi-container
└── README.md
```

---

## Installation & Setup

### Step 1: Download the Project zip from Canvas

### Step 2: Start Docker Desktop

### Step 3: Build and Run the Application

```bash
# Build and start both containers
docker-compose up --build
```

**What this does:**

- Builds the backend Docker image (Python 3.11 + Flask + scikit-learn)
- Builds the frontend Docker image (Node.js 22 + React + Vite)
- Starts both containers
- Creates a network for inter-container communication

### Step 4: Access the Application

Open your web browser and go to:

- **Frontend UI**: http://localhost:3000
- **Backend API**: http://localhost:5001/api/health

---

### Stop the Application

```bash
# Stop containers (press in terminal)
CTRL + C

# Stop and remove containers
docker-compose down

```

---

**Author:** Saurabh Suresh Kothari
