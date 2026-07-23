from datetime import date

from openmeteopy.core.base_api import BaseAPI
from openmeteopy.core.exceptions import ValidationError
from openmeteopy.core.request_builder import RequestBuilder
from openmeteopy.core.response import WeatherResponse
from openmeteopy.params.archive_vars import ArchiveModels, DailyArchiveVars, HourlyArchiveVars
from openmeteopy.params.units import CellSelection, PrecipitationUnit, TemperatureUnit, TimeFormat, WindSpeedUnit


class HistoricalAPI(BaseAPI):
    """Wraps the OpenMeteo Historical Weather Archive API.

    Retrieves historical weather data from 1940 onward for any location
    on Earth. Requires an explicit date range and at least one variable
    section (hourly or daily).

    Example:
        >>> from openmeteopy.params.archive_vars import HourlyArchiveVars
        >>> api = HistoricalAPI()
        >>> resp = api.get(
        ...     (52.52, 13.41),
        ...     hourly=[HourlyArchiveVars.TEMPERATURE_2M],
        ...     start_date="2023-01-01",
        ...     end_date="2023-01-31",
        ... )
    """

    BASE_URL = "https://archive-api.open-meteo.com/v1/archive"

    def get(
        self,
        location: tuple[float, float] | list[float] | str,
        *,
        hourly: list[HourlyArchiveVars | str] | None = None,
        daily: list[DailyArchiveVars | str] | None = None,
        start_date: str | date,
        end_date: str | date,
        temperature_unit: TemperatureUnit | str | None = None,
        wind_speed_unit: WindSpeedUnit | str | None = None,
        precipitation_unit: PrecipitationUnit | str | None = None,
        timeformat: TimeFormat | str | None = None,
        timezone: str | None = None,
        models: list[ArchiveModels | str] | ArchiveModels | str | None = None,
        cell_selection: CellSelection | str | None = None,
    ) -> WeatherResponse:
        """Fetch historical weather archive data.

        Args:
            location: ``(latitude, longitude)`` tuple/list or a place-name
                string resolved via the Geocoding API.
            hourly: Hourly variables to request.
            daily: Daily aggregate variables to request.
            start_date: Start of the date range (``YYYY-MM-DD``). Required.
            end_date: End of the date range (``YYYY-MM-DD``). Required.
            temperature_unit: ``celsius`` (default) or ``fahrenheit``.
            wind_speed_unit: ``kmh`` (default), ``ms``, ``mph``, or ``kn``.
            precipitation_unit: ``mm`` (default) or ``inch``.
            timeformat: ``iso8601`` (default) or ``unixtime``.
            timezone: tz database string like ``"America/Berlin"`` or
                ``"auto"`` to infer from location.
            models: One or more reanalysis models to use. Accepts a single
                value or a list.
            cell_selection: ``land`` (default), ``sea``, or ``nearest``.

        Returns:
            A WeatherResponse wrapping the raw API JSON.

        Raises:
            ValidationError: If parameters fail pre-flight checks.
            LocationNotFoundError: If a place-name string cannot be geocoded.
            APIError: On an HTTP-level error from the server.
            RateLimitError: On HTTP 429.
            ServerError: On HTTP 5xx.
            ConnectionError: If the server is unreachable.
        """
        self._validate(
            hourly=hourly,
            daily=daily,
            start_date=start_date,
            end_date=end_date,
        )

        lat, lon = self.resolve_location(location)

        if isinstance(models, (str, ArchiveModels)):
            models = [models]

        params = RequestBuilder(
            latitude=lat,
            longitude=lon,
            hourly=hourly,
            daily=daily,
            start_date=str(start_date) if start_date is not None else None,
            end_date=str(end_date) if end_date is not None else None,
            temperature_unit=temperature_unit,
            wind_speed_unit=wind_speed_unit,
            precipitation_unit=precipitation_unit,
            timeformat=timeformat,
            timezone=timezone,
            models=models,
            cell_selection=cell_selection,
        ).build()

        return self._get(params)

    def _validate(
        self,
        hourly,
        daily,
        start_date,
        end_date,
    ) -> None:
        """Validate parameters before making the API request.

        Args:
            hourly: Hourly variables requested.
            daily: Daily variables requested.
            start_date: Explicit start date.
            end_date: Explicit end date.

        Raises:
            ValidationError: If any parameter is invalid.
        """
        if not any([hourly, daily]):
            raise ValidationError(
                "At least one of hourly or daily must be specified."
            )
        if start_date is None or end_date is None:
            raise ValidationError(
                "start_date and end_date are both required for the Historical API."
            )


class HistoricalForecastAPI(HistoricalAPI):
    """Wraps the OpenMeteo Historical Archive API tuned for near-realtime reanalysis.

    Identical to HistoricalAPI but defaults to the ECMWF IFS analysis
    long-window model, which offers near-realtime reanalysis coverage.
    The ``models`` parameter can still be overridden per-call.

    Example:
        >>> from openmeteopy.params.archive_vars import HourlyArchiveVars
        >>> api = HistoricalForecastAPI()
        >>> resp = api.get(
        ...     (52.52, 13.41),
        ...     hourly=[HourlyArchiveVars.TEMPERATURE_2M],
        ...     start_date="2024-06-01",
        ...     end_date="2024-06-07",
        ... )
    """

    DEFAULT_PARAMS = {"models": "ecmwf_ifs_analysis_long_window"}
