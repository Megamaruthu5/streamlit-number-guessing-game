# 🎯 Number Guessing Game

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Application-FF4B4B?logo=streamlit&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI%2FCD-2088FF?logo=githubactions&logoColor=white)
![License](https://img.shields.io/badge/Status-Active-success)
![Python CI](https://github.com/Megamaruthu5/streamlit-number-guessing-game/actions/workflows/ci.yml/badge.svg)

![Docker CI/CD](https://github.com/Megamaruthu5/streamlit-number-guessing-game/actions/workflows/docker-publish.yml/badge.svg)

**A Python-based Number Guessing Game built with Streamlit and enhanced with Docker containerization and automated CI/CD using GitHub Actions.**

This project demonstrates practical application development and foundational Cloud & DevOps practices, including automated testing, containerization, image publishing, and workflow automation.

---

## 📌 Project Overview

The Number Guessing Game is an interactive web application where users try to guess a randomly generated number.

The project goes beyond application development by implementing a DevOps workflow to automate testing, Docker image building, and publishing to Docker Hub.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.11 |
| Frontend / UI | Streamlit |
| Testing | Pytest |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |
| Containerization | Docker |
| Container Registry | Docker Hub |
| Runtime Environment | Linux-based Docker container |

## 🏗️ Architecture

```mermaid
flowchart TD
    A[Developer] --> B[Git Push]
    B --> C[GitHub Repository]
    C --> D[GitHub Actions]
    D --> E[Install Dependencies]
    E --> F[Run Pytest]
    F --> G[Build Docker Image]
    G --> H[Authenticate using GitHub Secrets]
    H --> I[Push Image to Docker Hub]
    I --> J[Docker Image Available]
    J --> K[Run Container]
    K --> L[Streamlit Application]
```

## ⚙️ Features

- Interactive number guessing game.
- Python-based application logic.
- Modular project structure.
- Automated testing using Pytest.
- Continuous Integration using GitHub Actions.
- Docker-based application containerization.
- Automated Docker image publishing.
- Secure Docker Hub authentication using GitHub Secrets.

## 🚀 Run Locally

### Prerequisites

- Python 3.11 or later
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Megamaruthu5/streamlit-number-guessing-game.git
```

### 2. Navigate to the project

```bash
cd streamlit-number-guessing-game
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

Open your browser at:

`http://localhost:8501`

## 🐳 Run Using Docker

Docker allows the application to run in an isolated container without requiring a local Python environment.

### 1. Pull the Docker image

```bash
docker pull megha2505/number-guessing-game:latest
```

### 2. Run the container

```bash
docker run -d -p 8501:8501 --name guessing-game megha2505/number-guessing-game:latest
```

### 3. Access the application

`http://localhost:8501`

### Useful Docker commands

```bash
# Check running containers
docker ps

# View application logs
docker logs guessing-game

# Stop the container
docker stop guessing-game

# Start the container again
docker start guessing-game

# Remove the container
docker rm -f guessing-game
```

## 🧪 Run Automated Tests

The project uses Pytest for automated testing.

Run:

```bash
python -m pytest -v
```

GitHub Actions automatically executes the tests when code is pushed to the main branch or when a pull request targets main.

## 🔄 CI/CD Pipeline

GitHub Actions automates the project's build and publishing workflow.

**Pipeline stages:**

1. Checkout source code.
2. Set up Python.
3. Install project dependencies.
4. Execute automated tests.
5. Set up Docker Buildx.
6. Authenticate with Docker Hub using GitHub Secrets.
7. Build the Docker image.
8. Push the image to Docker Hub.

### GitHub Actions Workflows

- Python CI: Automated testing.
- Docker Build and Publish: Automated container image building and publishing.

## 📦 Docker Hub

**Public Docker image:**

[megha2505/number-guessing-game](https://hub.docker.com/r/megha2505/number-guessing-game)

Available tags:

- `latest`
- `v1`

## 📁 Project Structure

```text
streamlit-number-guessing-game/
│
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── docker-publish.yml
│
├── tests/
│   └── test_game.py
│
├── app.py
├── game.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## 🎓 Skills Demonstrated

Through this project, I gained practical experience with:

- Python application development.
- Linux-based container environments.
- Git and GitHub version control.
- Writing and executing automated tests.
- Docker image creation and container management.
- Docker Hub image publishing.
- GitHub Actions workflow automation.
- CI/CD fundamentals.
- Managing sensitive credentials through GitHub Secrets.

## 🔮 Future Improvements

- Deploy the application on AWS.
- Explore AWS EC2 and IAM integration.
- Implement container deployment on cloud infrastructure.
- Explore Kubernetes for container orchestration.
- Improve CI/CD with version-based image tagging.

## 👩‍💻 Author

**Megavarshini**

Aspiring Cloud & DevOps Engineer | Python Developer

- GitHub: [Megamaruthu5](https://github.com/Megamaruthu5)
- Docker Hub: [megha2505](https://hub.docker.com/u/megha2505)

---

⭐ If you find this project interesting, feel free to explore the repository and its implementation.

