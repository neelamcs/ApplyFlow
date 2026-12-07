
import os
import requests
import streamlit as st

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


try:
    API_URL = st.secrets["API_URL"]
except Exception:
    API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")


# Retry temporary failures on GET requests
retry_strategy = Retry(
    total=2,
    connect=2,
    read=2,
    status=2,
    backoff_factor=0.7,
    status_forcelist=[500, 502, 503, 504],
    allowed_methods={"GET"},
)

session = requests.Session()

adapter = HTTPAdapter(max_retries=retry_strategy)
session.mount("https://", adapter)
session.mount("http://", adapter)


def get_applications():
    response = session.get(
        f"{API_URL}/applications/",
        timeout=20
    )
    response.raise_for_status()
    return response.json()


def create_application(application_data):
    response = requests.post(
        f"{API_URL}/applications/",
        json=application_data,
        timeout=20
    )
    response.raise_for_status()
    return response.json()


def get_application(application_id):
    response = session.get(
        f"{API_URL}/applications/{application_id}",
        timeout=20
    )
    response.raise_for_status()
    return response.json()


def update_application(application_id, update_data):
    response = requests.patch(
        f"{API_URL}/applications/{application_id}",
        json=update_data,
        timeout=20
    )
    response.raise_for_status()
    return response.json()


def delete_application(application_id):
    response = requests.delete(
        f"{API_URL}/applications/{application_id}",
        timeout=20
    )
    response.raise_for_status()
    return True
