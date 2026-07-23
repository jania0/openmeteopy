import requests

from .exceptions import (
    APIError,
    RateLimitError,
    ServerError,
    ConnectionError,
)

class HTTPClient:
    """
    Thin HTTP Client.

    Responsibilities:
        - Send GET requests
        - Parse JSON responses
        - Translate HTTP / network errors into library exceptions
    """
    def __init__(self, timeout: int = 30):
        self.timeout = timeout

    def get(self, url: str, params: dict) -> dict:
        """
        Perform a GET request and return the parsed JSON body as a dict

        Raises:
            - ConnectionError   -- couldn't reach server

        """
        try:
            response = requests.get(url, params=params, timeout=self.timeout)
        except requests.exceptions.ConnectionError as e:
            raise ConnectionError(f"Could not connect to {url}") from e
        except requests.exceptions.Timeout as e:
            raise ConnectionError(f"Request to {url} timed out after {self.timeout}s") from e
        except requests.exceptions.RequestException as e:
            raise ConnectionError("Request failed") from e

        return self._handle_response(response)

    def _handle_response(self, response: requests.Response) -> dict:
        # Try to parse JSON regardless of status
        try:
            body = response.json()
        except ValueError:
            # Non-JSON body
            body = {}

        if response.status_code == 200:
            return body

        # Extract OpenMeteo's "reason" string if present
        reason = body.get("reason") if isinstance(body, dict) else None

        if response.status_code == 429:
            raise RateLimitError(
                "Rate limit exceeded",
                status_code=429,
                reason=reason
            )

        if response.status_code >= 500:
            raise ServerError(
                f"Server error {response.status_code}",
                status_code=response.status_code,
                reason=reason,
            )

        # Catch-all error for 4xx
        raise APIError(
            f"API error {response.status_code}",
            status_code=response.status_code,
            reason=reason,
        )


