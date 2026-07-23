from datetime import date

from openmeteopy.core.base_api import BaseAPI
from openmeteopy.core.exceptions import ValidationError
from openmeteopy.core.request_builder import RequestBuilder
from openmeteopy.core.response import WeatherResponse
from openmeteopy.params.satellite_vars import DailySatelliteVars, HourlySatelliteVars, SatelliteModels
from openmeteopy.params.solar import PanelOrientation
from openmeteopy.params.units import TimeFormat


class SatelliteRadiationAPI(BaseAPI):
    """Wraps the OpenMeteo Satellite Radiation API.

    Provides historical and near-realtime solar radiation data derived from
    satellite observations, including direct, diffuse, and global horizontal
    irradiance at hourly or daily resolution.

    Global tilted irradiance (GTI) variables require a ``panel`` orientation::

        from openmeteopy.params.solar import PanelOrientation
        from openmeteopy.params.satellite_vars import HourlySatelliteVars
        resp = api.get(
            (47.37, 8.54),
            hourly=[HourlySatelliteVars.GLOBAL_TILTED_IRRADIANCE],
            panel=PanelOrientation(tilt=30, azimuth=0),
            start_date="2024-07-01",
            end_date="2024-07-07",
        )

    Example:
        >>> from openmeteopy.params.satellite_vars import HourlySatelliteVars
        >>> api = SatelliteRadiationAPI()
        >>> resp = api.get(
        ...     (47.37, 8.54),
        ...     hourly=[HourlySatelliteVars.SHORTWAVE_RADIATION],
        ...     start_date="2024-01-01",
        ...     end_date="2024-01-31",
        ... )
    """

    BASE_URL = "https://satellite-radiation-api.open-meteo.com/v1/satellite-radiation"

    def get(
        self,
        location: tuple[float, float] | list[float] | str,
        *,
        hourly: list[HourlySatelliteVars | str] | None = None,
        daily: list[DailySatelliteVars | str] | None = None,
        models: list[SatelliteModels | str] | SatelliteModels | str | None = None,
        timeformat: TimeFormat | str | None = None,
        timezone: str | None = None,
        past_days: int | None = None,
        forecast_days: int | None = None,
        start_date: str | date | None = None,
        end_date: str | date | None = None,
        panel: PanelOrientation | None = None,
    ) -> WeatherResponse:
        """Fetch satellite-derived solar radiation data.

        Args:
            location: ``(latitude, longitude)`` tuple/list or a place-name
                string resolved via the Geocoding API.
            hourly: Hourly radiation variables to request.
            daily: Daily aggregate radiation variables to request.
            models: One or more satellite radiation models to use. Accepts a
                single value or a list.
            timeformat: ``iso8601`` (default) or ``unixtime``.
            timezone: tz database string like ``"Europe/Zurich"`` or
                ``"auto"`` to infer from location.
            past_days: Include this many past days in the response (0–92).
            forecast_days: Days ahead to forecast (1–7).
            start_date: Start of an explicit date range (``YYYY-MM-DD``).
            end_date: End of an explicit date range (``YYYY-MM-DD``).
                Required when ``start_date`` is given.
            panel: Solar panel orientation for GTI calculations. Required
                when requesting global tilted irradiance variables.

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
            past_days=past_days,
            forecast_days=forecast_days,
            start_date=start_date,
            end_date=end_date,
        )

        lat, lon = self.resolve_location(location)

        if isinstance(models, (str, SatelliteModels)):
            models = [models]

        tilt = panel.tilt if panel is not None else None
        azimuth = panel.azimuth if panel is not None else None

        params = RequestBuilder(
            latitude=lat,
            longitude=lon,
            hourly=hourly,
            daily=daily,
            models=models,
            timeformat=timeformat,
            timezone=timezone,
            past_days=past_days,
            forecast_days=forecast_days,
            start_date=str(start_date) if start_date is not None else None,
            end_date=str(end_date) if end_date is not None else None,
            tilt=tilt,
            azimuth=azimuth,
        ).build()

        return self._get(params)

    def _validate(
        self,
        hourly,
        daily,
        past_days,
        forecast_days,
        start_date,
        end_date,
    ) -> None:
        """Validate parameters before making the API request.

        Args:
            hourly: Hourly variables requested.
            daily: Daily variables requested.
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
        if past_days is not None and not (0 <= past_days <= 92):
            raise ValidationError("past_days must be between 0 and 92.")
        if forecast_days is not None and not (1 <= forecast_days <= 7):
            raise ValidationError("forecast_days must be between 1 and 7.")
        if (start_date is None) != (end_date is None):
            raise ValidationError(
                "start_date and end_date must both be provided or both omitted."
            )
