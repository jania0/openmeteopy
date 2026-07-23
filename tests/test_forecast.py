"""Tests for api.forecast.ForecastAPI."""

import sys
import os
from unittest.mock import patch, MagicMock

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from openmeteopy.api.forecast import ForecastAPI
from openmeteopy.api.geo import Location
from openmeteopy.core.exceptions import ValidationError
from openmeteopy.core.response import WeatherResponse
from openmeteopy.params.forecast_vars import HourlyForecastVar, DailyForecastVar, ForecastModels
from openmeteopy.params.solar import PanelOrientation


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _minimal_forecast_raw():
    return {
        "latitude": 43.65,
        "longitude": -79.38,
        "elevation": 76.0,
        "generationtime_ms": 1.0,
        "utc_offset_seconds": 0,
        "timezone": "UTC",
        "timezone_abbreviation": "UTC",
        "hourly": {
            "time": ["2024-01-01T00:00", "2024-01-01T01:00"],
            "temperature_2m": [-5.0, -5.1],
        },
    }


# ---------------------------------------------------------------------------
# Validation tests
# ---------------------------------------------------------------------------

class TestForecastAPIValidation:
    def test_get_raises_validation_error_when_no_variable_section_provided(self):
        api = ForecastAPI()
        with pytest.raises(ValidationError, match="At least one"):
            api.get((43.65, -79.38))

    def test_get_raises_validation_error_when_past_days_below_zero(self):
        api = ForecastAPI()
        with pytest.raises(ValidationError, match="past_days"):
            api.get(
                (43.65, -79.38),
                hourly=["temperature_2m"],
                past_days=-1,
            )

    def test_get_raises_validation_error_when_past_days_above_92(self):
        api = ForecastAPI()
        with pytest.raises(ValidationError, match="past_days"):
            api.get(
                (43.65, -79.38),
                hourly=["temperature_2m"],
                past_days=93,
            )

    def test_get_raises_validation_error_when_forecast_days_below_1(self):
        api = ForecastAPI()
        with pytest.raises(ValidationError, match="forecast_days"):
            api.get(
                (43.65, -79.38),
                hourly=["temperature_2m"],
                forecast_days=0,
            )

    def test_get_raises_validation_error_when_forecast_days_above_16(self):
        api = ForecastAPI()
        with pytest.raises(ValidationError, match="forecast_days"):
            api.get(
                (43.65, -79.38),
                hourly=["temperature_2m"],
                forecast_days=17,
            )

    def test_get_raises_validation_error_when_only_start_date_given(self):
        api = ForecastAPI()
        with pytest.raises(ValidationError, match="start_date"):
            api.get(
                (43.65, -79.38),
                hourly=["temperature_2m"],
                start_date="2024-01-01",
            )

    def test_get_raises_validation_error_when_only_end_date_given(self):
        api = ForecastAPI()
        with pytest.raises(ValidationError, match="start_date"):
            api.get(
                (43.65, -79.38),
                hourly=["temperature_2m"],
                end_date="2024-01-07",
            )


# ---------------------------------------------------------------------------
# Successful requests
# ---------------------------------------------------------------------------

class TestForecastAPIGetWithTupleLocation:
    def test_get_calls_http_client_with_correct_latitude(self):
        with patch("openmeteopy.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _minimal_forecast_raw()
            api = ForecastAPI()
            api.get((43.65, -79.38), hourly=["temperature_2m"])

        # HTTPClient.get is called with keyword args: get(url=..., params=...)
        call_params = mock_get.call_args.kwargs["params"]
        assert call_params["latitude"] == 43.65

    def test_get_calls_http_client_with_correct_longitude(self):
        with patch("openmeteopy.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _minimal_forecast_raw()
            api = ForecastAPI()
            api.get((43.65, -79.38), hourly=["temperature_2m"])

        call_params = mock_get.call_args.kwargs["params"]
        assert call_params["longitude"] == -79.38

    def test_get_returns_weather_response_instance(self):
        with patch("openmeteopy.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _minimal_forecast_raw()
            api = ForecastAPI()
            resp = api.get((43.65, -79.38), hourly=["temperature_2m"])

        assert isinstance(resp, WeatherResponse)


class TestForecastAPIGetWithStringLocation:
    def test_get_with_string_location_geocodes_first(self):
        toronto_location = Location(
            name="Toronto",
            latitude=43.70011,
            longitude=-79.4163,
        )
        with patch("openmeteopy.core.http_client.HTTPClient.get") as mock_get:
            # First call: geocoding; second call: forecast
            geocoding_result = {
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
            forecast_result = {
                "latitude": 43.70011,
                "longitude": -79.4163,
                "hourly": {
                    "time": ["2024-01-01T00:00"],
                    "temperature_2m": [-5.0],
                },
            }
            mock_get.side_effect = [geocoding_result, forecast_result]

            api = ForecastAPI()
            resp = api.get("Toronto", hourly=["temperature_2m"])

        assert mock_get.call_count == 2
        assert isinstance(resp, WeatherResponse)


class TestForecastAPIPanelOrientation:
    def test_get_passes_tilt_and_azimuth_when_panel_provided(self):
        with patch("openmeteopy.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _minimal_forecast_raw()
            api = ForecastAPI()
            panel = PanelOrientation(tilt=35.0, azimuth=0.0)
            api.get(
                (43.65, -79.38),
                hourly=[HourlyForecastVar.GLOBAL_TILTED_IRRADIANCE],
                panel=panel,
            )

        call_params = mock_get.call_args.kwargs["params"]
        assert call_params["tilt"] == 35.0
        assert call_params["azimuth"] == 0.0

    def test_get_does_not_include_tilt_when_no_panel(self):
        with patch("openmeteopy.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _minimal_forecast_raw()
            api = ForecastAPI()
            api.get((43.65, -79.38), hourly=["temperature_2m"])

        call_params = mock_get.call_args.kwargs["params"]
        assert "tilt" not in call_params
        assert "azimuth" not in call_params


class TestForecastAPIModelsNormalisation:
    def test_single_models_string_is_normalised_to_list(self):
        with patch("openmeteopy.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _minimal_forecast_raw()
            api = ForecastAPI()
            api.get(
                (43.65, -79.38),
                hourly=["temperature_2m"],
                models="best_match",
            )

        call_params = mock_get.call_args.kwargs["params"]
        # RequestBuilder joins the list into "best_match" - the important
        # check is that it serialised without error.
        assert "models" in call_params
        assert call_params["models"] == "best_match"

    def test_single_forecast_models_enum_is_normalised_to_list(self):
        with patch("openmeteopy.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _minimal_forecast_raw()
            api = ForecastAPI()
            api.get(
                (43.65, -79.38),
                hourly=["temperature_2m"],
                models=ForecastModels.BEST_MATCH,
            )

        call_params = mock_get.call_args.kwargs["params"]
        assert "models" in call_params
