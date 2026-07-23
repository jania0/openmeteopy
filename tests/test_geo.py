"""Tests for api.geo - GeocodingAPI and ElevationAPI."""

import sys
import os
from unittest.mock import patch, MagicMock

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from pyopenmeteo.api.geo import GeocodingAPI, ElevationAPI, Location
from pyopenmeteo.core.exceptions import LocationNotFoundError, ValidationError


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _toronto_result():
    return {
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


def _geocoding_response(results):
    return {"results": results}


# ---------------------------------------------------------------------------
# GeocodingAPI.search
# ---------------------------------------------------------------------------

class TestGeocodingAPISearch:
    def test_search_returns_location_with_correct_name(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _geocoding_response([_toronto_result()])
            api = GeocodingAPI()
            loc = api.search("Toronto")
        assert loc.name == "Toronto"

    def test_search_returns_location_with_correct_coordinates(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _geocoding_response([_toronto_result()])
            api = GeocodingAPI()
            loc = api.search("Toronto")
        assert loc.latitude == pytest.approx(43.70011)
        assert loc.longitude == pytest.approx(-79.4163)

    def test_search_returns_location_with_metadata(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _geocoding_response([_toronto_result()])
            api = GeocodingAPI()
            loc = api.search("Toronto")
        assert loc.country_code == "CA"
        assert loc.admin1 == "Ontario"
        assert loc.id == 6167865

    def test_search_raises_location_not_found_when_empty_results(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _geocoding_response([])
            api = GeocodingAPI()
            with pytest.raises(LocationNotFoundError) as exc_info:
                api.search("Atlantis")
        assert exc_info.value.query == "Atlantis"

    def test_search_raises_location_not_found_when_results_key_missing(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = {}
            api = GeocodingAPI()
            with pytest.raises(LocationNotFoundError):
                api.search("Nowhere")

    def test_search_raises_validation_error_if_name_too_short(self):
        api = GeocodingAPI()
        with pytest.raises(ValidationError, match="2 characters"):
            api.search("T")

    def test_search_raises_validation_error_if_whitespace_only_name(self):
        api = GeocodingAPI()
        with pytest.raises(ValidationError, match="2 characters"):
            api.search(" ")

    def test_search_raises_validation_error_if_count_too_low(self):
        api = GeocodingAPI()
        with pytest.raises(ValidationError, match="count"):
            api.search("Toronto", count=0)

    def test_search_raises_validation_error_if_count_too_high(self):
        api = GeocodingAPI()
        with pytest.raises(ValidationError, match="count"):
            api.search("Toronto", count=101)


# ---------------------------------------------------------------------------
# GeocodingAPI.search_all
# ---------------------------------------------------------------------------

class TestGeocodingAPISearchAll:
    def test_search_all_returns_list_of_location_objects(self):
        r2 = dict(_toronto_result())
        r2["name"] = "Toronto Junction"
        r2["id"] = 9999999

        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _geocoding_response([_toronto_result(), r2])
            api = GeocodingAPI()
            results = api.search_all("Toronto")

        assert isinstance(results, list)
        assert len(results) == 2
        assert all(isinstance(loc, Location) for loc in results)

    def test_search_all_returns_empty_list_when_no_results(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _geocoding_response([])
            api = GeocodingAPI()
            results = api.search_all("Nowhere")
        assert results == []


# ---------------------------------------------------------------------------
# GeocodingAPI.get_by_id
# ---------------------------------------------------------------------------

class TestGeocodingAPIGetById:
    def test_get_by_id_calls_correct_url(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _toronto_result()
            api = GeocodingAPI()
            loc = api.get_by_id(6167865)

        call_args = mock_get.call_args
        url = call_args[0][0] if call_args[0] else call_args[1]["url"]
        assert "get" in url

    def test_get_by_id_returns_location(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = _toronto_result()
            api = GeocodingAPI()
            loc = api.get_by_id(6167865)
        assert isinstance(loc, Location)
        assert loc.name == "Toronto"


# ---------------------------------------------------------------------------
# ElevationAPI.get
# ---------------------------------------------------------------------------

class TestElevationAPIGet:
    def test_get_returns_float_for_scalar_inputs(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = {"elevation": [76.0]}
            api = ElevationAPI()
            result = api.get(43.65, -79.38)
        assert result == 76.0
        assert isinstance(result, float)

    def test_get_returns_list_for_list_inputs(self):
        with patch("pyopenmeteo.core.http_client.HTTPClient.get") as mock_get:
            mock_get.return_value = {"elevation": [76.0, 35.0]}
            api = ElevationAPI()
            result = api.get([43.65, 48.85], [-79.38, 2.35])
        assert result == [76.0, 35.0]
        assert isinstance(result, list)

    def test_get_raises_validation_error_if_lat_lon_length_mismatch(self):
        api = ElevationAPI()
        with pytest.raises(ValidationError, match="same length"):
            api.get([43.65, 48.85], [-79.38])
