from datetime import date

from pyopenmeteo.core.base_api import BaseAPI
from pyopenmeteo.core.exceptions import ValidationError
from pyopenmeteo.core.request_builder import RequestBuilder
from pyopenmeteo.core.response import WeatherResponse
from pyopenmeteo.params.marine_vars import (
    CurrentMarineVars,
    DailyMarineVars,
    HourlyMarineVars,
    MarineModels,
    Minutely15MarineVars,
)
from pyopenmeteo.params.units import CellSelection, LengthUnit, TimeFormat


class MarineAPI(BaseAPI):
    """Wraps the OpenMeteo Marine Weather API.

    Provides ocean wave, current, and swell data for coastal and offshore
    locations worldwide. Supports hourly, daily, current-conditions, and
    15-minute interval sections.

    Example:
        >>> from pyopenmeteo.params.marine_vars import HourlyMarineVars
        >>> api = MarineAPI()
        >>> resp = api.get(
        ...     (51.5, 2.0),
        ...     hourly=[HourlyMarineVars.WAVE_HEIGHT],
        ...     forecast_days=3,
        ... )
    """

    BASE_URL = "https://marine-api.open-meteo.com/v1/marine"

    def get(
        self,
        location: tuple[float, float] | list[float] | str,
        *,
        hourly: list[HourlyMarineVars | str] | None = None,
        daily: list[DailyMarineVars | str] | None = None,
        current: list[CurrentMarineVars | str] | None = None,
        minutely_15: list[Minutely15MarineVars | str] | None = None,
        length_unit: LengthUnit | str | None = None,
        timeformat: TimeFormat | str | None = None,
        timezone: str | None = None,
        models: list[MarineModels | str] | MarineModels | str | None = None,
        past_days: int | None = None,
        forecast_days: int | None = None,
        past_hours: int | None = None,
        forecast_hours: int | None = None,
        past_minutely_15: int | None = None,
        forecast_minutely_15: int | None = None,
        start_date: str | date | None = None,
        end_date: str | date | None = None,
        cell_selection: CellSelection | str | None = None,
    ) -> WeatherResponse:
        """Fetch marine weather data.

        Args:
            location: ``(latitude, longitude)`` tuple/list or a place-name
                string resolved via the Geocoding API.
            hourly: Hourly marine variables to request.
            daily: Daily aggregate marine variables to request.
            current: Current-conditions marine variables to request.
            minutely_15: 15-minute interval marine variables to request.
            length_unit: ``metric`` (default) or ``imperial`` for wave
                heights and similar length measurements.
            timeformat: ``iso8601`` (default) or ``unixtime``.
            timezone: tz database string like ``"Europe/London"`` or
                ``"auto"`` to infer from location.
            models: One or more marine models to use. Accepts a single
                value or a list.
            past_days: Include this many past days in the response (0–92).
            forecast_days: Days ahead to forecast (1–16).
            past_hours: Past hours to include (alternative to ``past_days``).
            forecast_hours: Hours ahead to forecast (alternative to
                ``forecast_days``).
            past_minutely_15: Past 15-minute intervals to include.
            forecast_minutely_15: Number of 15-minute forecast intervals.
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
            current=current,
            minutely_15=minutely_15,
            past_days=past_days,
            forecast_days=forecast_days,
            start_date=start_date,
            end_date=end_date,
        )

        lat, lon = self.resolve_location(location)

        if isinstance(models, (str, MarineModels)):
            models = [models]

        params = RequestBuilder(
            latitude=lat,
            longitude=lon,
            hourly=hourly,
            daily=daily,
            current=current,
            minutely_15=minutely_15,
            length_unit=length_unit,
            timeformat=timeformat,
            timezone=timezone,
            models=models,
            past_days=past_days,
            forecast_days=forecast_days,
            past_hours=past_hours,
            forecast_hours=forecast_hours,
            past_minutely_15=past_minutely_15,
            forecast_minutely_15=forecast_minutely_15,
            start_date=str(start_date) if start_date is not None else None,
            end_date=str(end_date) if end_date is not None else None,
            cell_selection=cell_selection,
        ).build()

        return self._get(params)

    def _validate(
        self,
        hourly,
        daily,
        current,
        minutely_15,
        past_days,
        forecast_days,
        start_date,
        end_date,
    ) -> None:
        """Validate parameters before making the API request.

        Args:
            hourly: Hourly variables requested.
            daily: Daily variables requested.
            current: Current-conditions variables requested.
            minutely_15: 15-minute variables requested.
            past_days: Number of past days to include.
            forecast_days: Number of forecast days.
            start_date: Explicit start date.
            end_date: Explicit end date.

        Raises:
            ValidationError: If any parameter is invalid.
        """
        if not any([hourly, daily, current, minutely_15]):
            raise ValidationError(
                "At least one of hourly, daily, current, or minutely_15 must be specified."
            )
        if past_days is not None and not (0 <= past_days <= 92):
            raise ValidationError("past_days must be between 0 and 92.")
        if forecast_days is not None and not (1 <= forecast_days <= 16):
            raise ValidationError("forecast_days must be between 1 and 16.")
        if (start_date is None) != (end_date is None):
            raise ValidationError(
                "start_date and end_date must both be provided or both omitted."
            )
