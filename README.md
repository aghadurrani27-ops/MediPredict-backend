# 🏥 MediPredict AI Backend

MediPredict is an AI-powered diagnostic backend capable of processing medical data, images, and text to assist healthcare workflows. It features custom-trained machine learning models and connects to LLM/Vision APIs to provide fast, AI-backed diagnostic suggestions.

## 🚀 Features
* **Multi-Disease Prediction:** Training scripts for diabetes, heart, kidney, skin, eye, and nutrition models.
* **Computer Vision:** Image preprocessing and OCR engine for analyzing medical reports and X-rays.
* **FastAPI Backend:** High-speed REST API to handle incoming requests.
* **Fully Containerized:** Runs perfectly on any machine using Docker.

## 🛠️ Prerequisites
To run this project, you will need:
* [Docker](https://www.docker.com/products/docker-desktop/) installed on your machine.
* A `.env` file for your API keys and database credentials.

## 🔑 Environment Variables setup
Since the `.env` file is hidden for security, you must create one locally before running the server.
1. Create a file named `.env` inside the `ai_server` folder.
2. Add the following keys (ask the project admin for the actual values):
```text
GROQ_API_KEY=your_key_here
VISION_API_KEY=your_key_here
MONGO_URI=your_database_url_here