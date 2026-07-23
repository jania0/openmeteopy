from datetime import date

from openmeteopy.core.base_api import BaseAPI
from openmeteopy.core.exceptions import ValidationError
from openmeteopy.core.request_builder import RequestBuilder
from openmeteopy.core.response import WeatherResponse
from openmeteopy.params.ensemble_vars import DailyEnsembleVars, EnsembleModels, HourlyEnsembleVars
from openmeteopy.params.units import CellSelection, PrecipitationUnit, TemperatureUnit, TimeFormat, WindSpeedUnit


class EnsembleAPI(BaseAPI):
    """Wraps the OpenMeteo Ensemble Forecast API.

    Provides probabilistic weather forecasts from ensemble model runs,
    with up to 35 forecast days of hourly or daily data. A ``models``
    selection is required.

    Example:
        >>> from openmeteopy.params.ensemble_vars import HourlyEnsembleVars, EnsembleModels
        >>> api = EnsembleAPI()
        >>> resp = api.get(
        ...     (48.85, 2.35),
        ...     hourly=[HourlyEnsembleVars.TEMPERATURE_2M],
        ...     models=EnsembleModels.ICON_EU_EPS,
        ...     forecast_days=7,
        ... )
    """

    BASE_URL = "https://ensemble-api.open-meteo.com/v1/ensemble"

    def get(
        self,
        location: tuple[float, float] | list[float] | str,
        *,
        hourly: list[HourlyEnsembleVars | str] | None = None,
        daily: list[DailyEnsembleVars | str] | None = None,
        models: list[EnsembleModels | str] | EnsembleModels | str,
        temperature_unit: TemperatureUnit | str | None = None,
        wind_speed_unit: WindSpeedUnit | str | None = None,
        precipitation_unit: PrecipitationUnit | str | None = None,
        timeformat: TimeFormat | str | None = None,
        timezone: str | None = None,
        past_days: int | None = None,
        forecast_days: int | None = None,
        past_hours: int | None = None,
        forecast_hours: int | None = None,
        start_date: str | date | None = None,
        end_date: str | date | None = None,
        cell_selection: CellSelection | str | None = None,
    ) -> WeatherResponse:
        """Fetch ensemble weather forecast data.

        Args:
            location: ``(latitude, longitude)`` tuple/list or a place-name
                string resolved via the Geocoding API.
            hourly: Hourly variables to request.
            daily: Daily aggregate variables to request.
            models: One or more ensemble models to use. Required. Accepts a
                single value or a list.
            temperature_unit: ``celsius`` (default) or ``fahrenheit``.
            wind_speed_unit: ``kmh`` (default), ``ms``, ``mph``, or ``kn``.
            precipitation_unit: ``mm`` (default) or ``inch``.
            timeformat: ``iso8601`` (default) or ``unixtime``.
            timezone: tz database string like ``"Europe/Paris"`` or ``"auto"``
                to infer from location.
            past_days: Include this many past days in the response (0–92).
            forecast_days: Days ahead to forecast (1–35).
            past_hours: Past hours to include (alternative to ``past_days``).
            forecast_hours: Hours ahead to forecast (alternative to
                ``forecast_days``).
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
            models=models,
            past_days=past_days,
            forecast_days=forecast_days,
            start_date=start_date,
            end_date=end_date,
        )

        lat, lon = self.resolve_location(location)

        if isinstance(models, (str, EnsembleModels)):
            models = [models]

        params = RequestBuilder(
            latitude=lat,
            longitude=lon,
            hourly=hourly,
            daily=daily,
            models=models,
            temperature_unit=temperature_unit,
            wind_speed_unit=wind_speed_unit,
            precipitation_unit=precipitation_unit,
            timeformat=timeformat,
            timezone=timezone,
            past_days=past_days,
            forecast_days=forecast_days,
            past_hours=past_hours,
            forecast_hours=forecast_hours,
            start_date=str(start_date) if start_date is not None else None,
            end_date=str(end_date) if end_date is not None else None,
            cell_selection=cell_selection,
        ).build()

        return self._get(params)

    def _validate(
        self,
        hourly,
        daily,
        models,
        past_days,
        forecast_days,
        start_date,
        end_date,
    ) -> None:
        """Validate parameters before making the API request.

        Args:
            hourly: Hourly variables requested.
            daily: Daily variables requested.
            models: Ensemble model(s) requested.
            past_days: Number of past days to include.
            forecast_days: Number of forecast days.
            start_date: Explicit start date.
            end_date: Explicit end date.

        Raises:
            ValidationError: If any parameter is invalid.
        """
        if not any([hourly, daily]):
            raise ValidationError(
                "At least one of hourly or daily must be specified."
            )
        if not models:
            raise ValidationError("models is required for the Ensemble API.")
        if past_days is not None and not (0 <= past_days <= 92):
            raise ValidationError("past_days must be between 0 and 92.")
        if forecast_days is not None and not (1 <= forecast_days <= 35):
            raise ValidationError("forecast_days must be between 1 and 35.")
        if (start_date is None) != (end_date is None):
            raise ValidationError(
                "start_date and end_date must both be provided or both omitted."
            )
