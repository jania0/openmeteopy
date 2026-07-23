class MeteoPyError(Exception):
    """Base Exception. Catch this to catch anything from the library."""
    pass

class APIError(MeteoPyError):
    """
    The server returned an error response.
    OpenMeteo returns HTTP 400 with a JSON body like:
    {"error": true, "reason", "Parameter 'latitude' and 'longitude' must have the same number of elements"}
    """
    def __init__(self, message: str, status_code: int | None = None, reason: str | None = None):
        super().__init__(message)
        self.status_code = status_code
        self.reason = reason    # the 'reason' field from OpenMeteo

class RateLimitError(APIError):
    """HTTP 429 -- too many requests."""

class ServerError(APIError):
    """HTTP 500 -- server-side problem."""

class GeocodingError(MeteoPyError):
    """Base exception for location resolution failures."""
    pass

class LocationNotFoundError(GeocodingError):
    """
    The geocoding API returned zero results for the given place name.
    Raised when .results is empty.
    """
    def __init__(self, query: str):
        self.query = query
        super().__init__(f"No location found for: {query!r}")

class ValidationError(MeteoPyError):
    """
    Bad parameters caught before any HTTP request is made.
    E.g. abs(latitude) > 90
    """
    pass

class ConnectionError(MeteoPyError):
    """
    Could not reach the OpenMeteo servers.
    Wraps requests.exceptions.ConnectionError / Timeout.
    """

