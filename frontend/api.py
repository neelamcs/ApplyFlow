
import os
import requests
import streamlit as st


try:
    API_URL = st.secrets["API_URL"]
except Exception:
    API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")


def get_applications():
    response = requests.get(f"{API_URL}/applications/")
    response.raise_for_status()
    return response.json()


def create_application(application_data):
    response = requests.post(
        f"{API_URL}/applications/",
        json=application_data
    )
    response.raise_for_status()
    return response.json()


def get_application(application_id):
    response = requests.get(
        f"{API_URL}/applications/{application_id}"
    )
    response.raise_for_status()
    return response.json()


def update_application(application_id, update_data):
    response = requests.patch(
        f"{API_URL}/applications/{application_id}",
        json=update_data
    )
    response.raise_for_status()
    return response.json()


def delete_application(application_id):
    response = requests.delete(
        f"{API_URL}/applications/{application_id}"
    )
    response.raise_for_status()
    return True
