# ApplyFlow

A full-stack job application tracker designed to bring application management and progress tracking into one place.

ApplyFlow combines an interactive dashboard, application management, and progress analytics, built with Python, Streamlit, FastAPI, and PostgreSQL.

**Live Demo:** https://applyflow-neelam.streamlit.app  
**GitHub Repository:** https://github.com/neelamcs/ApplyFlow

## Screenshots

### Dashboard

![ApplyFlow Dashboard](frontend/screenshots/dashboard.png)

### Application Analytics

![Application Analytics](frontend/screenshots/analytics.png)

### Application Management

![Applications](frontend/screenshots/applications.png)

### Add an Application

![Add Application](frontend/screenshots/add-application.png)

*Note: Screenshots use fictional sample application data for demonstration purposes.*

## Features

- Add, edit, and delete job applications.
- Track application statuses: Applied, Interview, Offer, and Rejected.
- Search applications by company, role, or location.
- Filter applications by status.
- Sort applications by date or company name.
- View dashboard metrics and application statistics.
- Visualize monthly application activity and status distribution.
- Track interview, offer, and rejection rates.
- Validate user input through Pydantic schemas.
- Handle API errors and missing application records.
- Store application data in a persistent hosted PostgreSQL database.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend and interactive dashboard |
| FastAPI | Backend REST API |
| PostgreSQL (Neon) | Production database |
| SQLite | Local development database |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation |
| Requests | Frontend-to-backend API communication |
| Pandas | Data processing and dashboard analytics |
| Render | Backend deployment |
| Streamlit Community Cloud | Frontend deployment |

## Architecture

ApplyFlow follows a frontend-backend architecture. The Streamlit frontend communicates with the FastAPI backend through HTTP requests. The backend handles application logic, validation, and database operations using SQLAlchemy.

The production application uses Neon PostgreSQL, while local development uses SQLite by default.

```text
       Streamlit Frontend
               |
               v
           API Client
            (Requests)
               |
               v
        FastAPI REST API
               |
               v
          SQLAlchemy
               |
               v
       Database Connection
          /          \
         v            v
  Neon PostgreSQL   SQLite
   (Production)     (Local)
```

## Project Structure

```text
ApplyFlow/
│
├── backend/
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── frontend/
│   ├── screenshots/
│   │   ├── dashboard.png
│   │   ├── analytics.png
│   │   ├── applications.png
│   │   └── add-application.png
│   ├── api.py
│   └── app.py
│
├── .streamlit/
│   └── config.toml
│
├── .gitignore
├── README.md
├── requirements.txt
└── seed_demo.py
```

## Getting Started

### Prerequisites

- Python 3.10 or later
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/neelamcs/ApplyFlow.git
cd ApplyFlow
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the backend

```bash
uvicorn backend.main:app --reload
```

The FastAPI backend will run at:

`http://127.0.0.1:8000`

Interactive API documentation is available at:

`http://127.0.0.1:8000/docs`

### 5. Start the frontend

Open a second terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/app.py
```

The Streamlit application will open in your browser.

By default, local development uses SQLite. The application can use PostgreSQL when a `DATABASE_URL` environment variable is configured.

## Demo Data

ApplyFlow includes an optional script to populate the dashboard with fictional sample applications.

With the backend running and the virtual environment activated, run:

```bash
python seed_demo.py
```

The script adds nine fictional applications with different statuses and application dates. Existing matching company and role combinations are skipped to prevent duplicate demo records.

These records are intended for demonstration and testing purposes.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Check backend and database health |
| POST | `/applications/` | Create an application |
| GET | `/applications/` | Retrieve all applications |
| GET | `/applications/{id}` | Retrieve an application by ID |
| PATCH | `/applications/{id}` | Update application details |
| DELETE | `/applications/{id}` | Delete an application |

## Database

ApplyFlow uses SQLAlchemy as its ORM to interact with the database.

- **Local development:** SQLite stores records in `backend/applyflow.db`.
- **Production:** Neon PostgreSQL stores hosted application data.
- Database tables are initialized automatically when the backend starts.
- Database credentials are supplied through environment variables and are not committed to the repository.

## Deployment

ApplyFlow is deployed using three services:

| Component | Platform | Responsibility |
|---|---|---|
| Frontend | Streamlit Community Cloud | Hosts the user interface |
| Backend | Render | Hosts the FastAPI REST API |
| Database | Neon | Hosts the PostgreSQL database |

The frontend communicates with the deployed backend through an API URL configured using Streamlit secrets.

The hosted database keeps application records persistent across app refreshes and restarts.

**Note on free-tier hosting:** The backend is hosted on Render's free tier. After a period of inactivity, the service may spin down. The first request can take longer while the backend starts up. Subsequent requests should be faster.

## What I Learned

Since this was my first full-stack project, the biggest learning experience was understanding how all the different parts of an application work together. I gained a practical understanding of how a frontend communicates with a backend, how data moves through an API, and how it is stored, validated, and presented to the user.

Working on ApplyFlow also taught me to build features incrementally and test each layer before moving on. For example, testing the API with blank and whitespace-only company and role names helped me understand why validation needs to happen at the backend, not just in the frontend.

I also gained hands-on experience with database integration, environment variables, Git, GitHub, and deploying a full-stack application using cloud platforms.

## Future Improvements

- Add user authentication and individual application tracking.
- Introduce reminders and follow-up scheduling.
- Add application data export functionality.
- Improve analytics with additional application insights.
