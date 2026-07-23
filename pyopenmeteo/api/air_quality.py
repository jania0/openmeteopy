from datetime import date

from pyopenmeteo.core.base_api import BaseAPI
from pyopenmeteo.core.exceptions import ValidationError
from pyopenmeteo.core.request_builder import RequestBuilder
from pyopenmeteo.core.response import WeatherResponse
from pyopenmeteo.params.airquality_vars import CurrentAirQualityVars, HourlyAirQualityVars
from pyopenmeteo.params.units import TimeFormat


class AirQualityAPI(BaseAPI):
    """Wraps the OpenMeteo Air Quality API.

    Provides hourly air quality forecasts and current conditions including
    pollutant concentrations, pollen counts, and air quality indices for
    any location worldwide.

    Example:
        >>> from pyopenmeteo.params.airquality_vars import HourlyAirQualityVars
        >>> api = AirQualityAPI()
        >>> resp = api.get(
        ...     (48.85, 2.35),
        ...     hourly=[HourlyAirQualityVars.PM2_5],
        ...     forecast_days=3,
        ... )
    """

    BASE_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

    def get(
        self,
        location: tuple[float, float] | list[float] | str,
        *,
        hourly: list[HourlyAirQualityVars | str] | None = None,
        current: list[CurrentAirQualityVars | str] | None = None,
        timeformat: TimeFormat | str | None = None,
        timezone: str | None = None,
        past_days: int | None = None,
        forecast_days: int | None = None,
        past_hours: int | None = None,
        forecast_hours: int | None = None,
        start_date: str | date | None = None,
        end_date: str | date | None = None,
        domains: str | None = None,
    ) -> WeatherResponse:
        """Fetch air quality forecast data.

        Args:
            location: ``(latitude, longitude)`` tuple/list or a place-name
                string resolved via the Geocoding API.
            hourly: Hourly air quality variables to request.
            current: Current-conditions air quality variables to request.
                Accepts the same variable set as ``hourly``.
            timeformat: ``iso8601`` (default) or ``unixtime``.
            timezone: tz database string like ``"Europe/Paris"`` or
                ``"auto"`` to infer from location.
            past_days: Include this many past days in the response (0–92).
            forecast_days: Days ahead to forecast (1–7).
            past_hours: Past hours to include (alternative to ``past_days``).
            forecast_hours: Hours ahead to forecast (alternative to
                ``forecast_days``).
            start_date: Start of an explicit date range (``YYYY-MM-DD``).
            end_date: End of an explicit date range (``YYYY-MM-DD``).
                Required when ``start_date`` is given.
            domains: Air quality domain to use. One of ``"auto"``,
                ``"cams_europe"``, ``"cams_global_reanalysis"``, or
                ``"cams_global_forecast"``.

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
            current=current,
            past_days=past_days,
            forecast_days=forecast_days,
            start_date=start_date,
            end_date=end_date,
        )

        lat, lon = self.resolve_location(location)

        params = RequestBuilder(
            latitude=lat,
            longitude=lon,
            hourly=hourly,
            current=current,
            timeformat=timeformat,
            timezone=timezone,
            past_days=past_days,
            forecast_days=forecast_days,
            past_hours=past_hours,
            forecast_hours=forecast_hours,
            start_date=str(start_date) if start_date is not None else None,
            end_date=str(end_date) if end_date is not None else None,
            domains=domains,
        ).build()

        return self._get(params)

    def _validate(
        self,
        hourly,
        current,
        past_days,
        forecast_days,
        start_date,
        end_date,
    ) -> None:
        """Validate parameters before making the API request.

        Args:
            hourly: Hourly variables requested.
            current: Current-conditions variables requested.
            past_days: Number of past days to include.
            forecast_days: Number of forecast days.
            start_date: Explicit start date.
            end_date: Explicit end date.

        Raises:
            ValidationError: If any parameter is invalid.
        """
        if not any([hourly, current]):
            raise ValidationError(
                "At least one of hourly or current must be specified."
            )
        if past_days is not None and not (0 <= past_days <= 92):
            raise ValidationError("past_days must be between 0 and 92.")
        if forecast_days is not None and not (1 <= forecast_days <= 7):
            raise ValidationError("forecast_days must be between 1 and 7.")
        if (start_date is None) != (end_date is None):
            raise ValidationError(
                "start_date and end_date must both be provided or both omitted."
            )
