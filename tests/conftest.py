"""Shared pytest fixtures for the openmeteopy test suite."""

import sys
import os
import pytest
from unittest.mock import patch, MagicMock

# Ensure the project root is on the Python path so that bare module
# imports like `from openmeteopy.core.exceptions import ...` resolve correctly.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


@pytest.fixture
def sample_forecast_raw():
    """Minimal raw dict simulating a forecast response with hourly temperature_2m."""
    return {
        "latitude": 43.65,
        "longitude": -79.38,
        "elevation": 76.0,
        "generationtime_ms": 1.23,
        "utc_offset_seconds": -18000,
        "timezone": "America/Toronto",
        "timezone_abbreviation": "EST",
        "hourly": {
            "time": [
                "2024-01-01T00:00",
                "2024-01-01T01:00",
                "2024-01-01T02:00",
            ],
            "temperature_2m": [-5.1, -5.4, -5.8],
        },
        "hourly_units": {
            "time": "iso8601",
            "temperature_2m": "°C",
        },
    }


@pytest.fixture
def sample_daily_raw():
    """Minimal raw dict with daily temperature_2m_max for 3 days."""
    return {
        "latitude": 43.65,
        "longitude": -79.38,
        "elevation": 76.0,
        "generationtime_ms": 0.85,
        "utc_offset_seconds": -18000,
        "timezone": "America/Toronto",
        "timezone_abbreviation": "EST",
        "daily": {
            "time": ["2024-01-01", "2024-01-02", "2024-01-03"],
            "temperature_2m_max": [-3.0, -1.5, 0.2],
        },
        "daily_units": {
            "time": "iso8601",
            "temperature_2m_max": "°C",
        },
    }


@pytest.fixture
def sample_location_raw():
    """Dict simulating a geocoding API result for Toronto."""
    return {
        "results": [
            {
                "id": 6167865,
                "name": "Toronto",
                "latitude": 43.70011,
                "longitude": -79.4163,
                "elevation": 175.0,
                "timezone": "America/Toronto",
                "country": "Canada",
                "country_code": "CA",
                "admin1": "Ontario",
                "population": 2600000,
            }
        ]
    }


@pytest.fixture
def mock_http_get():
    """Patch HTTPClient.get and yield the mock object."""
    with patch("openmeteopy.core.http_client.HTTPClient.get") as mock_get:
        yield mock_get
