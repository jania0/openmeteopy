from datetime import date

from openmeteopy.core.base_api import BaseAPI
from openmeteopy.core.exceptions import ValidationError
from openmeteopy.core.request_builder import RequestBuilder
from openmeteopy.core.response import WeatherResponse
from openmeteopy.params.forecast_vars import (
    CurrentForecastVar,
    DailyForecastVar,
    ForecastModels,
    HourlyForecastVar,
    Minutely15ForecastVar,
)
from openmeteopy.params.solar import PanelOrientation
from openmeteopy.params.units import CellSelection, PrecipitationUnit, TemperatureUnit, TimeFormat, WindSpeedUnit


class ForecastAPI(BaseAPI):
    """Wraps the OpenMeteo Weather Forecast API.

    Provides up to 16 days of hourly, 15-minute, daily, and
    current-conditions forecast data for any location on Earth.

    Pressure-level variables (e.g. ``"temperature_850hPa"``) can be
    included directly in the ``hourly`` list using the
    ``params.pressure_levels.pressure_level()`` helper::

        from openmeteopy.params.pressure_levels import PressureVar, pressure_level
        resp = api.get(
            (43.65, -79.38),
            hourly=[pressure_level(PressureVar.TEMPERATURE, 850)],
        )

    Global tilted irradiance (GTI) variables require a ``panel``
    orientation to be supplied::

        from openmeteopy.params.solar import PanelOrientation
        from openmeteopy.params.forecast_vars import HourlyForecastVar
        resp = api.get(
            (43.65, -79.38),
            hourly=[HourlyForecastVar.GLOBAL_TILTED_IRRADIANCE],
            panel=PanelOrientation(tilt=35, azimuth=0),
        )

    Example:
        >>> from openmeteopy.params.forecast_vars import HourlyForecastVar, DailyForecastVar
        >>> api = ForecastAPI()
        >>> resp = api.get(
        ...     "Toronto",
        ...     hourly=[HourlyForecastVar.TEMPERATURE_2M],
        ...     daily=[DailyForecastVar.TEMPERATURE_2M_MAX],
        ...     timezone="America/Toronto",
        ... )
    """

    BASE_URL = "https://api.open-meteo.com/v1/forecast"

    def get(
        self,
        location: tuple[float, float] | list[float] | str,
        *,
        hourly: list[HourlyForecastVar | str] | None = None,
        daily: list[DailyForecastVar | str] | None = None,
        minutely_15: list[Minutely15ForecastVar | str] | None = None,
        current: list[CurrentForecastVar | str] | None = None,
        temperature_unit: TemperatureUnit | str | None = None,
        wind_speed_unit: WindSpeedUnit | str | None = None,
        precipitation_unit: PrecipitationUnit | str | None = None,
        timeformat: TimeFormat | str | None = None,
        timezone: str | None = None,
        past_days: int | None = None,
        forecast_days: int | None = None,
        past_hours: int | None = None,
        forecast_hours: int | None = None,
        past_minutely_15: int | None = None,
        forecast_minutely_15: int | None = None,
        start_date: str | date | None = None,
        end_date: str | date | None = None,
        start_hour: str | None = None,
        end_hour: str | None = None,
        models: list[ForecastModels | str] | ForecastModels | str | None = None,
        cell_selection: CellSelection | str | None = None,
        panel: PanelOrientation | None = None,
    ) -> WeatherResponse:
        """Fetch weather forecast data.

        Args:
            location: ``(latitude, longitude)`` tuple/list or a place-name
                string resolved via the Geocoding API.
            hourly: Hourly variables to request. Accepts any
                ``HourlyForecastVar`` member, a raw string (e.g.
                ``"temperature_2m"``), or a pressure-level string built
                with ``pressure_level()``.
            daily: Daily aggregate variables to request.
            minutely_15: 15-minute interval variables to request.
            current: Current-conditions variables to request.
            temperature_unit: ``celsius`` (default) or ``fahrenheit``.
            wind_speed_unit: ``kmh`` (default), ``ms``, ``mph``, or ``kn``.
            precipitation_unit: ``mm`` (default) or ``inch``.
            timeformat: ``iso8601`` (default) or ``unixtime``.
            timezone: tz database string like ``"America/Toronto"`` or
                ``"auto"`` to infer from location.
            past_days: Include this many past days in the response (0–92).
            forecast_days: Days ahead to forecast (1–16, default 7).
            past_hours: Past hours to include (alternative to
                ``past_days``).
            forecast_hours: Hours ahead to forecast (alternative to
                ``forecast_days``).
            past_minutely_15: Past 15-minute intervals to include.
            forecast_minutely_15: Number of 15-minute forecast intervals.
            start_date: Start of an explicit date range (``YYYY-MM-DD``).
            end_date: End of an explicit date range (``YYYY-MM-DD``).
                Required when ``start_date`` is given.
            start_hour: Start of an explicit hour range (ISO 8601 datetime).
            end_hour: End of an explicit hour range (ISO 8601 datetime).
            models: One or more weather models to use. Accepts a single
                value or a list.
            cell_selection: ``land`` (default), ``sea``, or ``nearest``.
            panel: Solar panel orientation for GTI calculations. Required
                when requesting ``global_tilted_irradiance`` variables.

        Returns:
            A WeatherResponse wrapping the raw API JSON.

        Raises:
            ValidationError: If parameters fail pre-flight checks.
            LocationNotFoundError: If a place-name string cannot be
                geocoded.
            APIError: On an HTTP-level error from the server.
            RateLimitError: On HTTP 429.
            ServerError: On HTTP 5xx.
            ConnectionError: If the server is unreachable.
        """
        self._validate(
            hourly=hourly,
            daily=daily,
            minutely_15=minutely_15,
            current=current,
            past_days=past_days,
            forecast_days=forecast_days,
            start_date=start_date,
            end_date=end_date,
        )

        lat, lon = self.resolve_location(location)

        if isinstance(models, (str, ForecastModels)):
            models = [models]

        tilt = panel.tilt if panel is not None else None
        azimuth = panel.azimuth if panel is not None else None

        params = RequestBuilder(
            latitude=lat,
            longitude=lon,
            hourly=hourly,
            daily=daily,
            minutely_15=minutely_15,
            current=current,
            temperature_unit=temperature_unit,
            wind_speed_unit=wind_speed_unit,
            precipitation_unit=precipitation_unit,
            timeformat=timeformat,
            timezone=timezone,
            past_days=past_days,
            forecast_days=forecast_days,
            past_hours=past_hours,
            forecast_hours=forecast_hours,
            past_minutely_15=past_minutely_15,
            forecast_minutely_15=forecast_minutely_15,
            start_date=str(start_date) if start_date is not None else None,
            end_date=str(end_date) if end_date is not None else None,
            start_hour=start_hour,
            end_hour=end_hour,
            models=models,
            cell_selection=cell_selection,
            tilt=tilt,
            azimuth=azimuth,
        ).build()

        return self._get(params)

    def _validate(
        self,
        hourly,
        daily,
        minutely_15,
        current,
        past_days,
        forecast_days,
        start_date,
        end_date,
    ) -> None:
        """Validate parameters before making the API request.

        Args:
            hourly: Hourly variables requested.
            daily: Daily variables requested.
            minutely_15: 15-minute variables requested.
            current: Current-conditions variables requested.
            past_days: Number of past days to include.
            forecast_days: Number of forecast days.
            start_date: Explicit start date.
            end_date: Explicit end date.

        Raises:
            ValidationError: If any parameter is invalid.
        """
        if not any([hourly, daily, minutely_15, current]):
            raise ValidationError(
                "At least one of hourly, daily, minutely_15, or current must be specified."
            )
        if past_days is not None and not (0 <= past_days <= 92):
            raise ValidationError("past_days must be between 0 and 92.")
        if forecast_days is not None and not (1 <= forecast_days <= 16):
            raise ValidationError("forecast_days must be between 1 and 16.")
        if (start_date is None) != (end_date is None):
            raise ValidationError(
                "start_date and end_date must both be provided or both omitted."
            )
