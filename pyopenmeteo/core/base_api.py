from pyopenmeteo.core.exceptions import ValidationError
from pyopenmeteo.core.http_client import HTTPClient
from pyopenmeteo.core.request_builder import RequestBuilder
from pyopenmeteo.core.response import WeatherResponse


class BaseAPI:
    """Shared base for all OpenMeteo API clients.

    Subclasses must define ``BASE_URL``. They may optionally define
    ``DEFAULT_PARAMS`` for endpoint-specific defaults that are merged
    into every request.

    Attributes:
        BASE_URL: The endpoint URL. Must be set by subclasses.
        DEFAULT_PARAMS: Params always included in every request.
    """

    BASE_URL: str = ""
    DEFAULT_PARAMS: dict = {}

    def __init__(self, timeout: int = 30, apikey: str | None = None):
        """Initialise the API client.

        Args:
            timeout: HTTP request timeout in seconds.
            apikey: Commercial API key for Open-Meteo plans.

        Raises:
            NotImplementedError: If the subclass has not defined BASE_URL.
        """
        if not self.BASE_URL:
            raise NotImplementedError("Subclasses must define BASE_URL")
        self._client = HTTPClient(timeout=timeout)
        self._apikey = apikey

    def resolve_location(
        self,
        location: tuple[float, float] | list[float] | str,
    ) -> tuple[float, float]:
        """Resolve a location to a ``(latitude, longitude)`` pair.

        Args:
            location: Either a ``(latitude, longitude)`` tuple/list of
                floats, or a place-name string resolved via the OpenMeteo
                Geocoding API.

        Returns:
            A ``(latitude, longitude)`` tuple of floats.

        Raises:
            ValidationError: If coordinates are out of valid range or the
                type is unsupported.
            LocationNotFoundError: If a place-name string yields no results.
        """
        if isinstance(location, (list, tuple)) and len(location) == 2:
            lat, lon = float(location[0]), float(location[1])
            if not (-90 <= lat <= 90):
                raise ValidationError(f"Latitude {lat} out of range [-90, 90].")
            if not (-180 <= lon <= 180):
                raise ValidationError(f"Longitude {lon} out of range [-180, 180].")
            return lat, lon

        if isinstance(location, str):
            # Local import avoids a circular dependency (api.geo imports core.base_api).
            from pyopenmeteo.api.geo import GeocodingAPI
            loc = GeocodingAPI(timeout=self._client.timeout, apikey=self._apikey).search(location)
            return loc.latitude, loc.longitude

        raise ValidationError(
            f"location must be a (lat, lon) tuple/list or a place name string, "
            f"got {type(location).__name__}"
        )

    def _build_params(self, **kwargs) -> dict:
        """Build a flat query-parameter dict from keyword arguments.

        Delegates to RequestBuilder: drops ``None`` values, joins lists
        with commas, and lowercases booleans.

        Args:
            **kwargs: Arbitrary keyword arguments to serialise.

        Returns:
            A flat ``dict`` suitable for use as URL query parameters.
        """
        return RequestBuilder(**kwargs).build()

    def _get(self, params: dict) -> WeatherResponse:
        """Perform a GET request and return a WeatherResponse.

        Merges ``DEFAULT_PARAMS``, injects the API key if set, then
        dispatches via the HTTP client.

        Args:
            params: Query parameters to send.

        Returns:
            A WeatherResponse wrapping the parsed JSON body.
        """
        merged = {**self.DEFAULT_PARAMS, **params}
        if self._apikey is not None:
            merged["apikey"] = self._apikey
        raw = self._client.get(url=self.BASE_URL, params=merged)
        return WeatherResponse(raw)
