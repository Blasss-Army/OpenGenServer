---
title: OpenGenServer
emoji: ⚡
colorFrom: yellow
colorTo: gray
sdk: docker
pinned: false
license: apache-2.0
short_description: A FastAPI-based backend deployed in a fully containerized en
---

# 🤖 OpenGenServer — FastAPI + Docker + Hugging Face Deployment

**OpenGenServer** is a production-ready backend API built with **FastAPI**, containerized with **Docker**, continuously deployed using **CI/CD pipelines**, and hosted on **Hugging Face Spaces**.  
It provides endpoints for user authentication, project management, and generative AI tasks, designed for scalability, automation, and real-world applications.

---

## 📜 Table of Contents

- [🚀 Project Overview](#-project-overview)
- [🧠 Features](#-features)
- [⚙️ Tech Stack](#️-tech-stack)
- [📁 Project Structure](#-project-structure)
- [🐳 Running Locally](#-running-locally)
- [📦 Docker Deployment](#-docker-deployment)
- [🔐 Environment Variables](#-environment-variables)
- [🔍 API Endpoints](#-api-endpoints)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

---

## 🚀 Project Overview

**OpenGenServer** is a modular backend system built to power generative AI projects. It offers user authentication, secure token handling, RESTful endpoints, text generation, and vector embedding — all packaged into a scalable API service.

This project demonstrates **real-world backend deployment** practices, including:

- Containerization with Docker 🐳
- Continuous Integration and Deployment (CI/CD) ⚙️
- Hosting on Hugging Face Spaces ☁️

---

## 🧠 Features

✅ **Authentication** — Secure JWT-based user registration and login.  
✅ **Generative AI** — Endpoints for text generation and embeddings.  
✅ **Modular API** — Clean architecture with routers, services, and schemas.  
✅ **Dockerized** — Fully portable and production-ready.  
✅ **CI/CD** — Automated testing and deployment pipeline.  
✅ **Hugging Face Integration** — Deployed as a Docker Space.  

---

## ⚙️ Tech Stack

| Component | Technology |
|----------|------------|
| **Backend Framework** | [FastAPI](https://fastapi.tiangolo.com/) |
| **Language** | Python 3.11 |
| **Server** | Uvicorn |
| **Containerization** | Docker |
| **CI/CD** | GitHub Actions |
| **Hosting** | Hugging Face Spaces |

---

## 📁 Project Structure

```
.
├── app/
│   ├── main.py              # FastAPI entry point
│   ├── routers_sql/         # Routers: auth, items, ai, etc.
│   ├── core/                # Security, config, utils
│   └── models/              # Database models (if any)
├── .github/workflows/ci.yml # GitHub Actions pipeline
├── Dockerfile               # Docker build instructions
├── .dockerignore            # Ignore unnecessary files
├── requirements.txt         # Dependencies
└── README.md                # Documentation
```

---

## 🐳 Running Locally

Clone the repo and install dependencies:

```bash
git clone https://github.com/<your-username>/OpenGenServer.git
cd OpenGenServer
python -m venv .venv
source .venv/bin/activate     # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Run the app locally:

```bash
uvicorn app.main:app --reload
```

Access it at: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 📦 Docker Deployment

Build and run the container locally:

```bash
docker build -t opengenserver .
docker run -p 7860:7860 opengenserver
```

Your app will be available at: [http://127.0.0.1:7860](http://127.0.0.1:7860)

---

## 🔐 Environment Variables

These must be configured in `.env` (locally) or **Settings → Variables** (in Hugging Face):

| Variable | Description |
|----------|-------------|
| `SECRET_KEY` | Random string used to sign JWT tokens |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time (e.g., 60) |
| `APP_ENV` | Environment (dev/prod) |

---

## 🔍 API Endpoints

Once running, visit:

- 📚 Swagger UI → `/docs`
- 📘 ReDoc → `/redoc`
- 🩺 Health Check → `/health`

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/auth/register` | Register a new user |
| `POST` | `/auth/login` | Login and receive JWT |
| `GET`  | `/auth/me` | Get current user info |

### Items
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/items` | Create a new item (auth required) |
| `GET`  | `/items` | Retrieve all items |

### Generative AI
| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/ai/generate` | Generate text |
| `POST` | `/ai/embed` | Generate embeddings |
| `POST` | `/ai/generate/stream` | Stream text generation (SSE) |

---

## 🚀 Deployment on Hugging Face Spaces

This project is deployed as a **Docker Space** on Hugging Face. Once pushed to GitHub, CI/CD automatically:

1. Runs tests ✅  
2. Builds the Docker image 🐳  
3. Deploys the container to Hugging Face ☁️  

Access your live API at:

```
https://<username>-<space>.hf.space/
```

Swagger UI:

```
https://<username>-<space>.hf.space/docs
```

---

## 🤝 Contributing

Contributions are welcome! Fork the repo, create a feature branch, and submit a pull request. Please ensure your code passes tests before submitting.

```bash
pytest
```

---

## 📄 License

This project is licensed under the MIT License.  
Feel free to use, modify, and distribute it for your own projects.

---

### 💡 Author
**Developed by:** Alberto Blasco Ventas  
**Contact:** albertoblasco55555@gmail.com

---

⭐ If you find this project useful, consider giving it a star on GitHub!
