class WeatherResponse:
    """Wraps the raw JSON dict returned by any OpenMeteo weather endpoint.

    The same JSON structure is shared across the Forecast, Historical,
    Ensemble, Seasonal, Climate, Marine, Air Quality, Satellite Radiation,
    and Flood APIs::

        {
            "latitude": ...,
            "longitude": ...,
            "elevation": ...,
            "generationtime_ms": ...,
            "utc_offset_seconds": ...,
            "timezone": ...,
            "timezone_abbreviation": ...,
            "hourly": {"time": [...], "temperature_2m": [...]},
            "hourly_units": {"temperature_2m": "°C"},
            "minutely_15": {...},
            "minutely_15_units": {...},
            "daily": {"time": [...], "temperature_2m_max": [...]},
            "daily_units": {...},
            "current": {"time": "...", "temperature_2m": ...},
            "current_units": {...},
        }

    Attributes:
        raw: The unmodified JSON dict as returned by the API.
        latitude: Snapped grid latitude actually used by the model.
        longitude: Snapped grid longitude actually used by the model.
        elevation: Grid cell elevation in metres.
        generationtime_ms: Server-side generation time in milliseconds.
        utc_offset_seconds: UTC offset for the requested timezone.
        timezone: tz database identifier used for the response.
        timezone_abbreviation: Short timezone label, e.g. ``"EST"``.
        hourly: Hourly data dict keyed by variable name.
        hourly_units: Unit labels for each hourly variable.
        minutely_15: 15-minute data dict keyed by variable name.
        minutely_15_units: Unit labels for each minutely_15 variable.
        daily: Daily data dict keyed by variable name.
        daily_units: Unit labels for each daily variable.
        current: Current-conditions dict keyed by variable name.
        current_units: Unit labels for each current variable.
    """

    def __init__(self, raw: dict):
        """Wrap a raw API JSON response.

        Args:
            raw: The parsed JSON body from an OpenMeteo API response.
        """
        self.raw = raw

        self.latitude: float | None = raw.get("latitude")
        self.longitude: float | None = raw.get("longitude")
        self.elevation: float | None = raw.get("elevation")
        self.generationtime_ms: float | None = raw.get("generationtime_ms")
        self.utc_offset_seconds: float | None = raw.get("utc_offset_seconds")
        self.timezone: str | None = raw.get("timezone")
        self.timezone_abbreviation: str | None = raw.get("timezone_abbreviation")

        self.hourly: dict = raw.get("hourly", {})
        self.hourly_units: dict = raw.get("hourly_units", {})
        self.minutely_15: dict = raw.get("minutely_15", {})
        self.minutely_15_units: dict = raw.get("minutely_15_units", {})
        self.daily: dict = raw.get("daily", {})
        self.daily_units: dict = raw.get("daily_units", {})
        self.current: dict = raw.get("current", {})
        self.current_units: dict = raw.get("current_units", {})

    # --- Presence checks ---------------------------------------------------

    def has_hourly(self) -> bool:
        """Return True if the response contains hourly data."""
        return bool(self.hourly.get("time"))

    def has_minutely_15(self) -> bool:
        """Return True if the response contains 15-minute data."""
        return bool(self.minutely_15.get("time"))

    def has_daily(self) -> bool:
        """Return True if the response contains daily data."""
        return bool(self.daily.get("time"))

    def has_current(self) -> bool:
        """Return True if the response contains current-conditions data."""
        return bool(self.current.get("time"))

    # --- Variable name helpers ---------------------------------------------

    def get_hourly(self) -> list[str]:
        """Return the list of hourly variable names (excluding ``"time"``).

        Returns:
            A list of variable name strings.
        """
        return [k for k in self.hourly if k != "time"] if self.has_hourly() else []

    def get_minutely_15(self) -> list[str]:
        """Return the list of 15-minute variable names (excluding ``"time"``).

        Returns:
            A list of variable name strings.
        """
        return [k for k in self.minutely_15 if k != "time"] if self.has_minutely_15() else []

    def get_daily(self) -> list[str]:
        """Return the list of daily variable names (excluding ``"time"``).

        Returns:
            A list of variable name strings.
        """
        return [k for k in self.daily if k != "time"] if self.has_daily() else []

    def get_current(self) -> list[str]:
        """Return the list of current-conditions variable names.

        Returns:
            A list of variable name strings (excluding ``"time"`` and
            ``"interval"``).
        """
        skip = {"time", "interval"}
        return [k for k in self.current if k not in skip] if self.has_current() else []

    # --- Formatters --------------------------------------------------------

    def to_dict(self) -> dict:
        """Return the raw JSON dict exactly as received from the API.

        Returns:
            The unmodified response body.
        """
        return self.raw

    def to_pandas(self, section: str = "hourly"):
        """Convert a data section to a pandas DataFrame.

        Args:
            section: One of ``"hourly"``, ``"daily"``, ``"minutely_15"``,
                or ``"current"``.

        Returns:
            A ``pd.DataFrame`` indexed by ``DatetimeIndex`` for time-series
            sections, or a single-row DataFrame for ``"current"``.

        Raises:
            ImportError: If pandas is not installed
                (``pip install pandas``).
            ValueError: If the requested section contains no data.
        """
        try:
            import pandas as pd
        except ImportError:
            raise ImportError("pandas is required: pip install pandas")

        data = getattr(self, section, {})
        if not data:
            raise ValueError(f"No data in section '{section}'.")

        df = pd.DataFrame(data)
        if "time" in df.columns:
            df["time"] = pd.to_datetime(df["time"])
            df = df.set_index("time")
        return df

    def to_numpy(self, section: str = "hourly") -> dict:
        """Convert a data section to a dict of NumPy arrays.

        The ``"time"`` key is returned as ``numpy.datetime64[s]``.
        All other keys are returned as ``float64`` arrays.

        Args:
            section: One of ``"hourly"``, ``"daily"``, ``"minutely_15"``,
                or ``"current"``.

        Returns:
            A ``dict`` mapping variable name to ``numpy.ndarray``.

        Raises:
            ImportError: If numpy is not installed
                (``pip install numpy``).
            ValueError: If the requested section contains no data.
        """
        try:
            import numpy as np
        except ImportError:
            raise ImportError("numpy is required: pip install numpy")

        data = getattr(self, section, {})
        if not data:
            raise ValueError(f"No data in section '{section}'.")

        result = {}
        for key, values in data.items():
            if key == "time":
                result[key] = np.array(values, dtype="datetime64[s]")
            else:
                result[key] = np.array(values, dtype=float)
        return result

    def to_csv(self, filepath: str, section: str = "hourly") -> None:
        """Write a data section to a CSV file.

        Args:
            filepath: Destination path for the CSV file.
            section: One of ``"hourly"``, ``"daily"``, ``"minutely_15"``,
                or ``"current"``.

        Raises:
            ImportError: If pandas is not installed.
            ValueError: If the requested section contains no data.
        """
        self.to_pandas(section).to_csv(filepath)

    def to_excel(self, filepath: str, section: str = "hourly") -> None:
        """Write a data section to an Excel ``.xlsx`` file.

        Requires ``openpyxl``: ``pip install openpyxl``.

        Args:
            filepath: Destination path for the ``.xlsx`` file.
            section: One of ``"hourly"``, ``"daily"``, ``"minutely_15"``,
                or ``"current"``.

        Raises:
            ImportError: If pandas or openpyxl is not installed.
            ValueError: If the requested section contains no data.
        """
        self.to_pandas(section).to_excel(filepath)

    def __repr__(self) -> str:
        sections = []
        if self.has_hourly():
            n = len(self.hourly.get("time", []))
            sections.append(f"hourly×{n}")
        if self.has_minutely_15():
            n = len(self.minutely_15.get("time", []))
            sections.append(f"minutely_15×{n}")
        if self.has_daily():
            n = len(self.daily.get("time", []))
            sections.append(f"daily×{n}")
        if self.has_current():
            sections.append("current")

        loc = (
            f"{self.latitude:.4f},{self.longitude:.4f}"
            if self.latitude is not None
            else "?"
        )
        body = ", ".join(sections) if sections else "no data"
        return f"WeatherResponse(loc={loc}; {body})"
