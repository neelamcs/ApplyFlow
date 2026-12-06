# ApplyFlow

A full-stack job application tracker designed to bring application management and progress tracking into one place.

ApplyFlow combines an interactive dashboard, application management, and progress analytics, built with Python, Streamlit, FastAPI, and SQLite.

## Screenshots

### Dashboard

![ApplyFlow Dashboard](frontend/screenshots/dashboard.png)

### Application Analytics

![Application Analytics](frontend/screenshots/analytics.png)

### Application Management

![Applications](frontend/screenshots/applications.png)

### Add an Application

![Add Application](frontend/screenshots/add-application.png)

*Note: The screenshots use fictional sample application data for demonstration purposes.*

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

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend and interactive dashboard |
| FastAPI | Backend REST API |
| SQLite | Database |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation |
| Requests | Frontend-to-backend API communication |
| Pandas | Data processing and dashboard analytics |

## Architecture

ApplyFlow follows a frontend-backend architecture. The Streamlit frontend communicates with the FastAPI backend through HTTP requests. The backend handles application logic and database operations using SQLAlchemy and SQLite.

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
  SQLAlchemy ORM
       |
       v
  SQLite Database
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

## Demo Data

ApplyFlow includes an optional script to populate the dashboard with fictional sample applications.

With the backend running and the virtual environment activated, open another terminal and run:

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

ApplyFlow uses SQLite to store job application records. SQLAlchemy handles database interactions through an ORM model, while Pydantic schemas validate incoming and outgoing data.

The database tables are initialized automatically when the backend starts. The local database file is stored in `backend/applyflow.db` and excluded from version control through `.gitignore`.

## What I Learned

Since this was my first full-stack project, the biggest learning experience was understanding how all the different parts of an application work together. I gained a practical understanding of how a frontend communicates with a backend, how data moves through an API, and how it is stored, validated, and presented to the user.

Working on ApplyFlow also taught me to build features incrementally and test each layer before moving on. For example, testing the API with blank and whitespace-only company and role names helped me understand why validation needs to happen at the backend, not just in the frontend.

## Future Improvements

- Deploy the application so it can be accessed online.
- Add user authentication and individual application tracking.
- Introduce reminders and follow-up scheduling.
- Add application data export functionality.
