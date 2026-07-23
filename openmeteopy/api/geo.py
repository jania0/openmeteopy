from dataclasses import dataclass

from openmeteopy.core.base_api import BaseAPI
from openmeteopy.core.exceptions import LocationNotFoundError, ValidationError
from openmeteopy.core.request_builder import RequestBuilder


@dataclass
class Location:
    """A resolved geographic location returned by the Geocoding API.

    Attributes:
        name: Localised location name.
        latitude: WGS84 latitude in decimal degrees.
        longitude: WGS84 longitude in decimal degrees.
        elevation: Elevation above mean sea level in metres.
        timezone: tz database identifier, e.g. ``"America/Toronto"``.
        country: Localised country name.
        country_code: ISO-3166-1 alpha-2 code, e.g. ``"CA"``.
        admin1: First-level administrative area (state or province).
        population: Approximate number of inhabitants.
        id: Unique GeoNames ID.
    """
    name: str
    latitude: float
    longitude: float
    elevation: float | None = None
    timezone: str | None = None
    country: str | None = None
    country_code: str | None = None
    admin1: str | None = None
    population: int | None = None
    id: int | None = None

    def __str__(self):
        parts = [self.name]
        if self.admin1:
            parts.append(self.admin1)
        if self.country_code:
            parts.append(self.country_code)
        return ", ".join(parts)


class GeocodingAPI(BaseAPI):
    """Wraps the OpenMeteo Geocoding API.

    Supports fuzzy place-name search with optional language localisation
    and country restriction.

    Example:
        >>> api = GeocodingAPI()
        >>> loc = api.search("Toronto")
        >>> print(loc.latitude, loc.longitude)
        43.7 -79.42
    """

    BASE_URL = "https://geocoding-api.open-meteo.com/v1/search"

    def search(
        self,
        name: str,
        count: int = 10,
        language: str = "en",
        country_code: str | None = None,
    ) -> Location:
        """Search by place name and return the top result.

        Args:
            name: Place name to search for (minimum 2 characters).
            count: Number of candidates to request from the API (1–100).
            language: BCP-47 language code for localised names.
            country_code: ISO-3166-1 alpha-2 code to restrict results.

        Returns:
            The top-ranked matching Location.

        Raises:
            LocationNotFoundError: If the API returns zero results.
            ValidationError: If ``name`` is fewer than 2 characters or
                ``count`` is outside [1, 100].
        """
        results = self.search_all(
            name=name, count=count, language=language, country_code=country_code
        )
        if not results:
            raise LocationNotFoundError(name)
        return results[0]

    def search_all(
        self,
        name: str,
        count: int = 10,
        language: str = "en",
        country_code: str | None = None,
    ) -> list[Location]:
        """Search by place name and return all matching results.

        Useful when you want to present the user with ambiguous matches
        before committing to a single location.

        Args:
            name: Place name to search for (minimum 2 characters).
            count: Number of results to request from the API (1–100).
            language: BCP-47 language code for localised names.
            country_code: ISO-3166-1 alpha-2 code to restrict results.

        Returns:
            A list of matching Location objects, possibly empty.

        Raises:
            ValidationError: If ``name`` is fewer than 2 characters or
                ``count`` is outside [1, 100].
        """
        if len(name.strip()) < 2:
            raise ValidationError("Geocoding query must be at least 2 characters.")
        if not (1 <= count <= 100):
            raise ValidationError("count must be between 1 and 100.")

        params = RequestBuilder(
            name=name,
            count=count,
            language=language,
            countryCode=country_code,
            format="json",
        ).build()

        raw = self._client.get(self.BASE_URL, params)
        results = raw.get("results") or []
        return [_parse_location(r) for r in results]

    def get_by_id(self, id: int) -> Location:
        """Resolve a location by its GeoNames numeric ID.

        Useful when you have stored an ID from a previous search and want
        to avoid repeating the fuzzy lookup.

        Args:
            id: GeoNames numeric identifier.

        Returns:
            The resolved Location.
        """
        url = "https://geocoding-api.open-meteo.com/v1/get"
        raw = self._client.get(url, {"id": id})
        return _parse_location(raw)


def _parse_location(data: dict) -> Location:
    return Location(
        name=data["name"],
        latitude=data["latitude"],
        longitude=data["longitude"],
        elevation=data.get("elevation"),
        timezone=data.get("timezone"),
        country=data.get("country"),
        country_code=data.get("country_code"),
        admin1=data.get("admin1"),
        population=data.get("population"),
        id=data.get("id"),
    )


class ElevationAPI(BaseAPI):
    """Wraps the OpenMeteo Elevation API.

    Returns terrain elevation from the Copernicus DEM 2021 release
    (GLO-90) at approximately 90 m resolution.

    Example:
        >>> api = ElevationAPI()
        >>> api.get(43.65, -79.38)
        76.0
        >>> api.get([43.65, 48.85], [-79.38, 2.35])
        [76.0, 35.0]
    """

    BASE_URL = "https://api.open-meteo.com/v1/elevation"

    def get(
        self,
        latitude: float | list[float],
        longitude: float | list[float],
    ) -> float | list[float]:
        """Get terrain elevation for one or more coordinates.

        Args:
            latitude: Single float or a list of up to 100 floats.
            longitude: Single float or a list of up to 100 floats.
                Must have the same length as ``latitude``.

        Returns:
            A single float for scalar inputs, or a list of floats for
            multiple coordinates.

        Raises:
            ValidationError: If ``latitude`` and ``longitude`` have
                different lengths.
            APIError: On an HTTP-level error from the server.
        """
        single = not isinstance(latitude, list)
        lats = [latitude] if single else latitude
        lons = [longitude] if single else longitude

        if len(lats) != len(lons):
            raise ValidationError(
                f"latitude and longitude must have the same length, "
                f"got {len(lats)} and {len(lons)}."
            )

        params = RequestBuilder(latitude=lats, longitude=lons).build()
        raw = self._client.get(self.BASE_URL, params)
        elevations = raw["elevation"]
        return elevations[0] if single else elevations
