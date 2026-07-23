from datetime import date

from openmeteopy.core.base_api import BaseAPI
from openmeteopy.core.exceptions import ValidationError
from openmeteopy.core.request_builder import RequestBuilder
from openmeteopy.core.response import WeatherResponse
from openmeteopy.params.seasonal_vars import (
    DailySeasonalVars,
    HourlyVars as HourlySeasonalVars,
    MonthlySeasonalVars,
    SeasonalModels,
    WeeklySeasonalVars,
)
from openmeteopy.params.units import CellSelection, PrecipitationUnit, TemperatureUnit, TimeFormat, WindSpeedUnit


class SeasonalAPI(BaseAPI):
    """Wraps the OpenMeteo Seasonal Forecast API.

    Provides long-range probabilistic forecasts with up to 274 forecast
    days across hourly, daily, weekly, and monthly resolutions.

    Example:
        >>> from openmeteopy.params.seasonal_vars import MonthlySeasonalVars
        >>> api = SeasonalAPI()
        >>> resp = api.get(
        ...     (35.68, 139.69),
        ...     monthly=[MonthlySeasonalVars.TEMPERATURE_2M_MEAN],
        ...     forecast_days=180,
        ... )
    """

    BASE_URL = "https://seasonal-api.open-meteo.com/v1/seasonal"

    def get(
        self,
        location: tuple[float, float] | list[float] | str,
        *,
        hourly: list[HourlySeasonalVars | str] | None = None,
        daily: list[DailySeasonalVars | str] | None = None,
        weekly: list[WeeklySeasonalVars | str] | None = None,
        monthly: list[MonthlySeasonalVars | str] | None = None,
        models: list[SeasonalModels | str] | SeasonalModels | str | None = None,
        temperature_unit: TemperatureUnit | str | None = None,
        wind_speed_unit: WindSpeedUnit | str | None = None,
        precipitation_unit: PrecipitationUnit | str | None = None,
        timeformat: TimeFormat | str | None = None,
        timezone: str | None = None,
        past_days: int | None = None,
        forecast_days: int | None = None,
        start_date: str | date | None = None,
        end_date: str | date | None = None,
        cell_selection: CellSelection | str | None = None,
    ) -> WeatherResponse:
        """Fetch seasonal weather forecast data.

        Args:
            location: ``(latitude, longitude)`` tuple/list or a place-name
                string resolved via the Geocoding API.
            hourly: Hourly variables to request.
            daily: Daily aggregate variables to request.
            weekly: Weekly aggregate variables to request.
            monthly: Monthly aggregate variables to request.
            models: One or more seasonal forecast models to use. Accepts a
                single value or a list.
            temperature_unit: ``celsius`` (default) or ``fahrenheit``.
            wind_speed_unit: ``kmh`` (default), ``ms``, ``mph``, or ``kn``.
            precipitation_unit: ``mm`` (default) or ``inch``.
            timeformat: ``iso8601`` (default) or ``unixtime``.
            timezone: tz database string like ``"Asia/Tokyo"`` or ``"auto"``
                to infer from location.
            past_days: Include this many past days in the response (0–92).
            forecast_days: Days ahead to forecast (1–274).
            start_date: Start of an explicit date range (``YYYY-MM-DD``).
            end_date: End of an explicit date range (``YYYY-MM-DD``).
                Required when ``start_date`` is given.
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
            weekly=weekly,
            monthly=monthly,
            past_days=past_days,
            forecast_days=forecast_days,
            start_date=start_date,
            end_date=end_date,
        )

        lat, lon = self.resolve_location(location)

        if isinstance(models, (str, SeasonalModels)):
            models = [models]

        params = RequestBuilder(
            latitude=lat,
            longitude=lon,
            hourly=hourly,
            daily=daily,
            weekly=weekly,
            monthly=monthly,
            models=models,
            temperature_unit=temperature_unit,
            wind_speed_unit=wind_speed_unit,
            precipitation_unit=precipitation_unit,
            timeformat=timeformat,
            timezone=timezone,
            past_days=past_days,
            forecast_days=forecast_days,
            start_date=str(start_date) if start_date is not None else None,
            end_date=str(end_date) if end_date is not None else None,
            cell_selection=cell_selection,
        ).build()

        return self._get(params)

    def _validate(
        self,
        hourly,
        daily,
        weekly,
        monthly,
        past_days,
        forecast_days,
        start_date,
        end_date,
    ) -> None:
        """Validate parameters before making the API request.

        Args:
            hourly: Hourly variables requested.
            daily: Daily variables requested.
            weekly: Weekly variables requested.
            monthly: Monthly variables requested.
            past_days: Number of past days to include.
            forecast_days: Number of forecast days.
            start_date: Explicit start date.
            end_date: Explicit end date.

        Raises:
            ValidationError: If any parameter is invalid.
        """
        if not any([hourly, daily, weekly, monthly]):
            raise ValidationError(
                "At least one of hourly, daily, weekly, or monthly must be specified."
            )
        if past_days is not None and not (0 <= past_days <= 92):
            raise ValidationError("past_days must be between 0 and 92.")
        if forecast_days is not None and not (1 <= forecast_days <= 274):
            raise ValidationError("forecast_days must be between 1 and 274.")
        if (start_date is None) != (end_date is None):
            raise ValidationError(
                "start_date and end_date must both be provided or both omitted."
            )
