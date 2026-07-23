"""Tests for api.historical.HistoricalAPI."""

import sys
import os
from unittest.mock import patch

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from pyopenmeteo.api.historical import HistoricalAPI
from pyopenmeteo.core.exceptions import ValidationError
from pyopenmeteo.core.response import WeatherResponse


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _minimal_historical_raw():
    return {
        "latitude": 52.52,
        "longitude": 13.41,
        "elevation": 38.0,
        "generationtime_ms": 1.0,
        "utc_offset_seconds": 0,
        "timezone": "UTC",
        "timezone_abbreviation": "UTC",
        "hourly": {
            "time": ["2023-01-01T00:00", "2023-01-01T01:00"],
            "temperature_2m": [2.0, 1.8],
        },
    }


# ---------------------------------------------------------------------------
# Validation tests
# ---------------------------------------------------------------------------

class TestHistoricalAPIValidation:
    def test_get_raises_validation_error_when_start_date_missing(self):
        """HistoricalAPI requires both start_date and end_date.
        Calling without end_date (omitting it entirely) should raise ValidationError.
        """
        api = HistoricalAPI()
        # The function signature has start_date/end_date as required keyword args
        # but at runtime the validation checks for None.
        with pytest.raises((ValidationError, TypeError)):
            api.get(
                (52.52, 13.41),
                hourly=["temperature_2m"],
                start_date=None,
                end_date=None,
            )

    def test_get_raises_validation_error_when_no_hourly_or_daily(self):
        api = HistoricalAPI()
        with pytest.raises(ValidationError, match="At least one"):
            api.get(
                (52.52, 13.41),
                start_date="2023-01-01",
                end_date="2023-01-31",
            )

    def test_get_raises_validation_error_when_both_variables_are_none(self):
        api = HistoricalAPI()
        with pytest.raises(ValidationError):
            api.get(
                (52.52, 13.41),
                hourly=None,
                daily=None,
                start_date="2023-01-01",
                end_date="2023-01-31",
            )


# ---------------------------------------------------------------------------
# Successful requests
# ---------------------------------------------------------------------------

class TestHistoricalAPIGet:
    def test_get_calls_correct_archive_base_url(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _minimal_historical_raw()
            api = HistoricalAPI()
            api.get(
                (52.52, 13.41),
                hourly=["temperature_2m"],
                start_date="2023-01-01",
                end_date="2023-01-31",
            )

        called_url = mock_get.call_args.kwargs["url"]
        assert "archive-api.open-meteo.com" in called_url

    def test_get_returns_weather_response_instance(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _minimal_historical_raw()
            api = HistoricalAPI()
            resp = api.get(
                (52.52, 13.41),
                hourly=["temperature_2m"],
                start_date="2023-01-01",
                end_date="2023-01-31",
            )

        assert isinstance(resp, WeatherResponse)

    def test_get_passes_start_and_end_date_in_params(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _minimal_historical_raw()
            api = HistoricalAPI()
            api.get(
                (52.52, 13.41),
                hourly=["temperature_2m"],
                start_date="2023-01-01",
                end_date="2023-01-31",
            )

        call_params = mock_get.call_args.kwargs["params"]
        assert call_params["start_date"] == "2023-01-01"
        assert call_params["end_date"] == "2023-01-31"

    def test_get_with_daily_variables_succeeds(self):
        raw = {
            "latitude": 52.52,
            "longitude": 13.41,
            "daily": {
                "time": ["2023-01-01", "2023-01-02"],
                "temperature_2m_max": [3.0, 4.0],
            },
        }
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = raw
            api = HistoricalAPI()
            resp = api.get(
                (52.52, 13.41),
                daily=["temperature_2m_max"],
                start_date="2023-01-01",
                end_date="2023-01-02",
            )

        assert isinstance(resp, WeatherResponse)
        assert resp.has_daily()
