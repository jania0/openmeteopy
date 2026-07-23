from datetime import date

from openmeteopy.core.base_api import BaseAPI
from openmeteopy.core.exceptions import ValidationError
from openmeteopy.core.request_builder import RequestBuilder
from openmeteopy.core.response import WeatherResponse
from openmeteopy.params.flood_vars import DailyFloodVars, FloodModels


class FloodAPI(BaseAPI):
    """Wraps the OpenMeteo Global Flood API.

    Provides daily river discharge forecasts with up to 210 forecast days.
    Ensemble mode returns individual ensemble member columns in the response.

    Example:
        >>> from openmeteopy.params.flood_vars import DailyFloodVars
        >>> api = FloodAPI()
        >>> resp = api.get(
        ...     (48.20, 16.37),
        ...     daily=[DailyFloodVars.RIVER_DISCHARGE],
        ...     forecast_days=30,
        ... )
    """

    BASE_URL = "https://flood-api.open-meteo.com/v1/flood"

    def get(
        self,
        location: tuple[float, float] | list[float] | str,
        *,
        daily: list[DailyFloodVars | str],
        past_days: int | None = None,
        forecast_days: int | None = None,
        start_date: str | date | None = None,
        end_date: str | date | None = None,
        models: list[FloodModels | str] | FloodModels | str | None = None,
        ensemble: bool | None = None,
    ) -> WeatherResponse:
        """Fetch river discharge flood forecast data.

        Args:
            location: ``(latitude, longitude)`` tuple/list or a place-name
                string resolved via the Geocoding API.
            daily: Daily flood variables to request. Required.
            past_days: Include this many past days in the response (0–92).
            forecast_days: Days ahead to forecast (1–210).
            start_date: Start of an explicit date range (``YYYY-MM-DD``).
            end_date: End of an explicit date range (``YYYY-MM-DD``).
                Required when ``start_date`` is given.
            models: One or more hydrological models to use. Accepts a single
                value or a list.
            ensemble: When ``True``, returns all ensemble members as separate
                columns in the response.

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
            past_days=past_days,
            forecast_days=forecast_days,
            start_date=start_date,
            end_date=end_date,
        )

        lat, lon = self.resolve_location(location)

        if isinstance(models, (str, FloodModels)):
            models = [models]

        params = RequestBuilder(
            latitude=lat,
            longitude=lon,
            daily=daily,
            past_days=past_days,
            forecast_days=forecast_days,
            start_date=str(start_date) if start_date is not None else None,
            end_date=str(end_date) if end_date is not None else None,
            models=models,
            ensemble=ensemble,
        ).build()

        return self._get(params)

    def _validate(
        self,
        daily,
        past_days,
        forecast_days,
        start_date,
        end_date,
    ) -> None:
        """Validate parameters before making the API request.

        Args:
            daily: Daily variables requested.
            past_days: Number of past days to include.
            forecast_days: Number of forecast days.
            start_date: Explicit start date.
            end_date: Explicit end date.

        Raises:
            ValidationError: If any parameter is invalid.
        """
        if not daily:
            raise ValidationError("daily variables are required for the Flood API.")
        if past_days is not None and not (0 <= past_days <= 92):
            raise ValidationError("past_days must be between 0 and 92.")
        if forecast_days is not None and not (1 <= forecast_days <= 210):
            raise ValidationError("forecast_days must be between 1 and 210.")
        if (start_date is None) != (end_date is None):
            raise ValidationError(
                "start_date and end_date must both be provided or both omitted."
            )
