# AI-Powered Smart Campus Assistant API

## Live Demo
https://smart-campus-assisstant.onrender.com

## Overview
The **AI-Powered Smart Campus Assistant API** is a backend application designed to
answer campus-related queries such as library timings, exams, and hostel information.

The project is built using **Flask** and follows a clean, scalable backend architecture
with **JWT-based authentication** and a dedicated **AI service layer** for handling
intelligent responses.

## Features
- JWT-based authentication for secure API access
- AI-powered campus question answering
- RESTful API design
- Clean service-based architecture
- Application factory pattern in Flask
- Deployed on Render using Gunicorn

## Tech Stack
- **Language:** Python  
- **Backend Framework:** Flask  
- **Authentication:** Flask-JWT-Extended  
- **Database:** SQLite  
- **ORM:** Flask-SQLAlchemy  
- **Production Server:** Gunicorn  
- **Deployment Platform:** Render  

## Project Structure
smart_campus_assistant/
├── run.py
├── Procfile
├── requirements.txt
├── README.md
├── app/
│ ├── init.py
│ ├── routes.py
│ ├── services/
│ │ └── ai_service.py
│ ├── models/
│ │ └── campus.py
│ ├── utils/
│ │ └── validators.py
│ └── pycache/
└── venv/

## API Endpoints

### Health Check
**GET** `/api/health`

Response:
```json
{
  "status": "ok"
}
Login
POST /api/login

Request Body:

json
{
  "username": "testuser"
}
Response:
json
{
  "token": "<JWT_TOKEN>"
}
Query (JWT Protected)
POST /api/query

Headers:
Authorization: Bearer <JWT_TOKEN>

Request Body:
json
{
  "question": "Where is the library?"
}

Response:
json
{
  "question": "Where is the library?",
  "answer": "The library is open from 9 AM to 8 PM."
}
Run Locally
1. Clone the repository
git clone https://github.com/shatakshi-tech/smart-campus-assistant.git
cd smart-campus-assistant
2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
4. Run the application
python run.py

The server will start at:
http://127.0.0.1:5000

Deployment
The application is deployed on Render using Gunicorn.
Each push to the main branch triggers an automatic redeployment.

Future Improvements
Integration with real LLMs (OpenAI / Hugging Face)

Admin dashboard for managing campus data

Swagger / OpenAPI documentation

Unit and integration testing

Rate limiting and caching

Author
Shatakshi Sharma
B.Tech CSE | Backend Development | Python & Flask