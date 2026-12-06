from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from backend.database import engine, Base, SessionLocal
from backend.models import Application
from backend.schemas import (
    ApplicationCreate,
    ApplicationUpdate,
    ApplicationResponse
)

app = FastAPI(title="ApplyFlow API")

Base.metadata.create_all(bind=engine)


# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Home route
@app.get("/")
def home():
    return {"message": "Welcome to ApplyFlow!"}


# Database health check
@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected"}

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )


# Create a new application
@app.post(
    "/applications/",
    response_model=ApplicationResponse
)
def create_application(
    application: ApplicationCreate,
    db: Session = Depends(get_db)
):
    try:
        db_application = Application(**application.model_dump())

        db.add(db_application)
        db.commit()
        db.refresh(db_application)

        return db_application

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not create application. Please try again."
        )


# Get all applications
@app.get(
    "/applications/",
    response_model=list[ApplicationResponse]
)
def get_applications(db: Session = Depends(get_db)):
    try:
        applications = db.query(Application).all()
        return applications

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Could not retrieve applications."
        )


# Get a single application by ID
@app.get(
    "/applications/{application_id}",
    response_model=ApplicationResponse
)
def get_application(
    application_id: int,
    db: Session = Depends(get_db)
):
    try:
        application = db.query(Application).filter(
            Application.id == application_id
        ).first()

        if application is None:
            raise HTTPException(
                status_code=404,
                detail="Application not found"
            )

        return application

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Could not retrieve application."
        )


# Update an application
@app.patch(
    "/applications/{application_id}",
    response_model=ApplicationResponse
)
def update_application(
    application_id: int,
    application: ApplicationUpdate,
    db: Session = Depends(get_db)
):
    try:
        db_application = db.query(Application).filter(
            Application.id == application_id
        ).first()

        if db_application is None:
            raise HTTPException(
                status_code=404,
                detail="Application not found"
            )

        update_data = application.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_application, key, value)

        db.commit()
        db.refresh(db_application)

        return db_application

    except HTTPException:
        raise

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not update application. Please try again."
        )


# Delete an application
@app.delete("/applications/{application_id}")
def delete_application(
    application_id: int,
    db: Session = Depends(get_db)
):
    try:
        db_application = db.query(Application).filter(
            Application.id == application_id
        ).first()

        if db_application is None:
            raise HTTPException(
                status_code=404,
                detail="Application not found"
            )

        db.delete(db_application)
        db.commit()

        return {
            "message": "Application deleted successfully"
        }

    except HTTPException:
        raise

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not delete application. Please try again."
        )