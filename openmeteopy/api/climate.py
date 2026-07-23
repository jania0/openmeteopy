from datetime import date

from openmeteopy.core.base_api import BaseAPI
from openmeteopy.core.exceptions import ValidationError
from openmeteopy.core.request_builder import RequestBuilder
from openmeteopy.core.response import WeatherResponse
from openmeteopy.params.climate_vars import ClimateModels, DailyClimateVars
from openmeteopy.params.units import CellSelection, PrecipitationUnit, TemperatureUnit, TimeFormat, WindSpeedUnit


class ClimateAPI(BaseAPI):
    """Wraps the OpenMeteo Climate Change API.

    Provides daily climate projections (1950–2100) based on CMIP6 models
    downscaled to 10 km resolution. Requires an explicit date range and
    daily variables.

    Example:
        >>> from openmeteopy.params.climate_vars import DailyClimateVars, ClimateModels
        >>> api = ClimateAPI()
        >>> resp = api.get(
        ...     (40.71, -74.01),
        ...     daily=[DailyClimateVars.TEMPERATURE_2M_MAX],
        ...     models=[ClimateModels.MRI_AGCM3_2_S],
        ...     start_date="2050-01-01",
        ...     end_date="2050-12-31",
        ... )
    """

    BASE_URL = "https://climate-api.open-meteo.com/v1/climate"

    def get(
        self,
        location: tuple[float, float] | list[float] | str,
        *,
        daily: list[DailyClimateVars | str],
        start_date: str | date,
        end_date: str | date,
        models: list[ClimateModels | str] | ClimateModels | str | None = None,
        temperature_unit: TemperatureUnit | str | None = None,
        wind_speed_unit: WindSpeedUnit | str | None = None,
        precipitation_unit: PrecipitationUnit | str | None = None,
        timeformat: TimeFormat | str | None = None,
        timezone: str | None = None,
        cell_selection: CellSelection | str | None = None,
    ) -> WeatherResponse:
        """Fetch climate projection data.

        Args:
            location: ``(latitude, longitude)`` tuple/list or a place-name
                string resolved via the Geocoding API.
            daily: Daily variables to request. Required.
            start_date: Start of the date range (``YYYY-MM-DD``). Required.
            end_date: End of the date range (``YYYY-MM-DD``). Required.
            models: One or more CMIP6 climate models to use. Accepts a single
                value or a list.
            temperature_unit: ``celsius`` (default) or ``fahrenheit``.
            wind_speed_unit: ``kmh`` (default), ``ms``, ``mph``, or ``kn``.
            precipitation_unit: ``mm`` (default) or ``inch``.
            timeformat: ``iso8601`` (default) or ``unixtime``.
            timezone: tz database string like ``"America/New_York"`` or
                ``"auto"`` to infer from location.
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
            daily=daily,
            start_date=start_date,
            end_date=end_date,
        )

        lat, lon = self.resolve_location(location)

        if isinstance(models, (str, ClimateModels)):
            models = [models]

        params = RequestBuilder(
            latitude=lat,
            longitude=lon,
            daily=daily,
            start_date=str(start_date) if start_date is not None else None,
            end_date=str(end_date) if end_date is not None else None,
            models=models,
            temperature_unit=temperature_unit,
            wind_speed_unit=wind_speed_unit,
            precipitation_unit=precipitation_unit,
            timeformat=timeformat,
            timezone=timezone,
            cell_selection=cell_selection,
        ).build()

        return self._get(params)

    def _validate(
        self,
        daily,
        start_date,
        end_date,
    ) -> None:
        """Validate parameters before making the API request.

        Args:
            daily: Daily variables requested.
            start_date: Explicit start date.
            end_date: Explicit end date.

        Raises:
            ValidationError: If any parameter is invalid.
        """
        if not daily:
            raise ValidationError("daily variables are required for the Climate API.")
        if start_date is None or end_date is None:
            raise ValidationError(
                "start_date and end_date are both required for the Climate API."
            )
