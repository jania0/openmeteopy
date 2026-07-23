"""Tests for core.http_client.HTTPClient."""

import sys
import os
import json
from unittest.mock import patch, MagicMock

import pytest
import requests

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from pyopenmeteo.core.http_client import HTTPClient
from pyopenmeteo.core.exceptions import (
    APIError,
    RateLimitError,
    ServerError,
    ConnectionError as MeteoPyConnectionError,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _make_mock_response(status_code: int, body: dict | None = None):
    """Build a mock requests.Response with the given status and JSON body."""
    mock_resp = MagicMock()
    mock_resp.status_code = status_code
    if body is not None:
        mock_resp.json.return_value = body
    else:
        mock_resp.json.side_effect = ValueError("No JSON")
    return mock_resp


# ---------------------------------------------------------------------------
# Successful responses
# ---------------------------------------------------------------------------

class TestHTTPClientSuccess:
    def test_200_response_returns_parsed_json(self):
        payload = {"latitude": 43.65, "longitude": -79.38}
        mock_resp = _make_mock_response(200, payload)

        with patch("requests.get", return_value=mock_resp):
            client = HTTPClient()
            result = client.get("https://example.com", {})

        assert result == payload

    def test_200_response_passes_params_to_requests_get(self):
        mock_resp = _make_mock_response(200, {"ok": True})

        with patch("requests.get", return_value=mock_resp) as mock_req:
            client = HTTPClient(timeout=10)
            client.get("https://example.com/api", {"key": "value"})

        mock_req.assert_called_once_with(
            "https://example.com/api",
            params={"key": "value"},
            timeout=10,
        )


# ---------------------------------------------------------------------------
# HTTP error responses
# ---------------------------------------------------------------------------

class TestHTTPClientErrorResponses:
    def test_429_raises_rate_limit_error(self):
        mock_resp = _make_mock_response(429, {"reason": "Too many requests"})

        with patch("requests.get", return_value=mock_resp):
            client = HTTPClient()
            with pytest.raises(RateLimitError) as exc_info:
                client.get("https://example.com", {})

        assert exc_info.value.status_code == 429

    def test_500_raises_server_error(self):
        mock_resp = _make_mock_response(500, {"reason": "Internal server error"})

        with patch("requests.get", return_value=mock_resp):
            client = HTTPClient()
            with pytest.raises(ServerError) as exc_info:
                client.get("https://example.com", {})

        assert exc_info.value.status_code == 500

    def test_503_raises_server_error(self):
        mock_resp = _make_mock_response(503, {})

        with patch("requests.get", return_value=mock_resp):
            client = HTTPClient()
            with pytest.raises(ServerError) as exc_info:
                client.get("https://example.com", {})

        assert exc_info.value.status_code == 503

    def test_400_raises_api_error_with_reason_from_json_body(self):
        body = {"error": True, "reason": "Parameter 'latitude' is required"}
        mock_resp = _make_mock_response(400, body)

        with patch("requests.get", return_value=mock_resp):
            client = HTTPClient()
            with pytest.raises(APIError) as exc_info:
                client.get("https://example.com", {})

        assert exc_info.value.status_code == 400
        assert exc_info.value.reason == "Parameter 'latitude' is required"

    def test_400_raises_api_error_with_none_reason_when_no_reason_in_body(self):
        mock_resp = _make_mock_response(400, {"error": True})

        with patch("requests.get", return_value=mock_resp):
            client = HTTPClient()
            with pytest.raises(APIError) as exc_info:
                client.get("https://example.com", {})

        assert exc_info.value.reason is None

    def test_rate_limit_error_is_subclass_of_api_error(self):
        mock_resp = _make_mock_response(429, {})

        with patch("requests.get", return_value=mock_resp):
            client = HTTPClient()
            with pytest.raises(APIError):
                client.get("https://example.com", {})

    def test_server_error_is_subclass_of_api_error(self):
        mock_resp = _make_mock_response(500, {})

        with patch("requests.get", return_value=mock_resp):
            client = HTTPClient()
            with pytest.raises(APIError):
                client.get("https://example.com", {})


# ---------------------------------------------------------------------------
# Network-level errors
# ---------------------------------------------------------------------------

class TestHTTPClientNetworkErrors:
    def test_requests_connection_error_raises_meteopy_connection_error(self):
        with patch(
            "requests.get",
            side_effect=requests.exceptions.ConnectionError("Connection refused"),
        ):
            client = HTTPClient()
            with pytest.raises(MeteoPyConnectionError, match="Could not connect"):
                client.get("https://example.com", {})

    def test_requests_timeout_raises_meteopy_connection_error(self):
        with patch(
            "requests.get",
            side_effect=requests.exceptions.Timeout("Read timed out"),
        ):
            client = HTTPClient(timeout=5)
            with pytest.raises(MeteoPyConnectionError, match="timed out"):
                client.get("https://example.com", {})

    def test_connection_error_is_subclass_of_meteopy_error(self):
        from pyopenmeteo.core.exceptions import MeteoPyError

        with patch(
            "requests.get",
            side_effect=requests.exceptions.ConnectionError("fail"),
        ):
            client = HTTPClient()
            with pytest.raises(MeteoPyError):
                client.get("https://example.com", {})

    def test_timeout_wraps_original_exception(self):
        original = requests.exceptions.Timeout("timed out")

        with patch("requests.get", side_effect=original):
            client = HTTPClient()
            with pytest.raises(MeteoPyConnectionError) as exc_info:
                client.get("https://example.com", {})

        assert exc_info.value.__cause__ is original
