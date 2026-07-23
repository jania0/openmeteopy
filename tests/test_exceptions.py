"""Tests for core.exceptions - hierarchy, attributes, and messages."""

import sys
import os

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from pyopenmeteo.core.exceptions import (
    MeteoPyError,
    APIError,
    RateLimitError,
    ServerError,
    GeocodingError,
    LocationNotFoundError,
    ValidationError,
    ConnectionError,
)


class TestMeteoPyErrorBase:
    def test_all_exceptions_are_subclasses_of_meteopy_error(self):
        for exc_class in (
            APIError,
            RateLimitError,
            ServerError,
            GeocodingError,
            LocationNotFoundError,
            ValidationError,
            ConnectionError,
        ):
            assert issubclass(exc_class, MeteoPyError), (
                f"{exc_class.__name__} should be a subclass of MeteoPyError"
            )

    def test_meteopy_error_is_exception_subclass(self):
        assert issubclass(MeteoPyError, Exception)


class TestAPIError:
    def test_api_error_stores_status_code(self):
        err = APIError("bad request", status_code=400, reason="Missing latitude")
        assert err.status_code == 400

    def test_api_error_stores_reason(self):
        err = APIError("bad request", status_code=400, reason="Missing latitude")
        assert err.reason == "Missing latitude"

    def test_api_error_message_is_accessible(self):
        err = APIError("something went wrong")
        assert "something went wrong" in str(err)

    def test_api_error_status_code_defaults_to_none(self):
        err = APIError("error")
        assert err.status_code is None

    def test_api_error_reason_defaults_to_none(self):
        err = APIError("error")
        assert err.reason is None


class TestRateLimitError:
    def test_rate_limit_error_is_subclass_of_api_error(self):
        assert issubclass(RateLimitError, APIError)

    def test_rate_limit_error_stores_status_code(self):
        err = RateLimitError("Rate limit exceeded", status_code=429)
        assert err.status_code == 429

    def test_rate_limit_error_can_be_caught_as_api_error(self):
        with pytest.raises(APIError):
            raise RateLimitError("Rate limit exceeded", status_code=429)


class TestServerError:
    def test_server_error_is_subclass_of_api_error(self):
        assert issubclass(ServerError, APIError)

    def test_server_error_stores_status_code(self):
        err = ServerError("Internal server error", status_code=500)
        assert err.status_code == 500

    def test_server_error_can_be_caught_as_api_error(self):
        with pytest.raises(APIError):
            raise ServerError("Internal server error", status_code=500)


class TestLocationNotFoundError:
    def test_location_not_found_stores_query(self):
        err = LocationNotFoundError("Atlantis")
        assert err.query == "Atlantis"

    def test_location_not_found_message_contains_query(self):
        err = LocationNotFoundError("Atlantis")
        assert "Atlantis" in str(err)

    def test_location_not_found_is_subclass_of_geocoding_error(self):
        assert issubclass(LocationNotFoundError, GeocodingError)

    def test_location_not_found_is_subclass_of_meteopy_error(self):
        assert issubclass(LocationNotFoundError, MeteoPyError)


class TestValidationError:
    def test_validation_error_is_raised_with_message(self):
        with pytest.raises(ValidationError, match="latitude"):
            raise ValidationError("latitude out of range")

    def test_validation_error_is_subclass_of_meteopy_error(self):
        assert issubclass(ValidationError, MeteoPyError)


class TestConnectionError:
    def test_connection_error_is_subclass_of_meteopy_error(self):
        assert issubclass(ConnectionError, MeteoPyError)

    def test_connection_error_carries_message(self):
        err = ConnectionError("Could not reach server")
        assert "Could not reach server" in str(err)
