# Exceptions

All exceptions raised by meteopy are subclasses of `MeteoPyError`. Import them from `core.exceptions`.

```python
from openmeteopy.core.exceptions import (
    MeteoPyError,
    APIError,
    RateLimitError,
    ServerError,
    GeocodingError,
    LocationNotFoundError,
    ValidationError,
    ConnectionError,
)
```

## Exception hierarchy

```
MeteoPyError
├── APIError
│   ├── RateLimitError
│   └── ServerError
├── GeocodingError
│   └── LocationNotFoundError
├── ValidationError
└── ConnectionError
```

## MeteoPyError

The base class for every exception in the library. Catch this to handle any meteopy error in a single `except` clause.

```python
from openmeteopy.core.exceptions import MeteoPyError
from openmeteopy.api.forecast import ForecastAPI
from openmeteopy.params.forecast_vars import HourlyForecastVar

try:
    resp = ForecastAPI().get(
        (43.65, -79.38),
        hourly=[HourlyForecastVar.TEMPERATURE_2M],
    )
except MeteoPyError as e:
    print(f"meteopy error: {e}")
```

## APIError

Raised when the OpenMeteo server returns an HTTP error response.

**Attributes:**

| Attribute | Type | Description |
|---|---|---|
| `status_code` | `int \| None` | The HTTP status code returned by the server. |
| `reason` | `str \| None` | The `"reason"` field from the OpenMeteo JSON error body. |

```python
from openmeteopy.core.exceptions import APIError
from openmeteopy.api.forecast import ForecastAPI
from openmeteopy.params.forecast_vars import HourlyForecastVar

try:
    resp = ForecastAPI().get(
        (43.65, -79.38),
        hourly=[HourlyForecastVar.TEMPERATURE_2M],
    )
except APIError as e:
    print(f"HTTP {e.status_code}: {e.reason}")
```

## RateLimitError

A subclass of `APIError` raised on HTTP 429 (Too Many Requests). Indicates you have exceeded the OpenMeteo free-tier rate limit. Consider adding a commercial API key or spacing out requests.

```python
from openmeteopy.core.exceptions import RateLimitError

try:
    resp = api.get(...)
except RateLimitError:
    print("Rate limit hit - slow down requests or upgrade your plan.")
```

## ServerError

A subclass of `APIError` raised on HTTP 5xx responses. Indicates a server-side problem at OpenMeteo. The `status_code` attribute carries the exact HTTP status (500, 502, 503, etc.).

```python
from openmeteopy.core.exceptions import ServerError

try:
    resp = api.get(...)
except ServerError as e:
    print(f"OpenMeteo server error (HTTP {e.status_code}). Try again later.")
```

## GeocodingError

Base class for errors during location resolution. Raised by `GeocodingAPI` and by any weather API that accepts a place-name string as `location`.

## LocationNotFoundError

A subclass of `GeocodingError` raised when the Geocoding API returns zero results for the given place name.

**Attributes:**

| Attribute | Type | Description |
|---|---|---|
| `query` | `str` | The place-name string that produced no results. |

```python
from openmeteopy.core.exceptions import LocationNotFoundError
from openmeteopy.api.forecast import ForecastAPI
from openmeteopy.params.forecast_vars import HourlyForecastVar

try:
    resp = ForecastAPI().get(
        "Zzzyxvqwerty",   # nonsense place name
        hourly=[HourlyForecastVar.TEMPERATURE_2M],
    )
except LocationNotFoundError as e:
    print(f"Could not find location: {e.query!r}")
```

## ValidationError

Raised before any HTTP request is made when parameters fail pre-flight validation. Common causes:

- No variable section supplied (`hourly`, `daily`, `minutely_15`, or `current` all omitted)
- `past_days` or `forecast_days` outside valid range
- Only one of `start_date` / `end_date` provided
- `latitude` outside `[-90, 90]` or `longitude` outside `[-180, 180]`
- `PanelOrientation.tilt` outside `[0, 90]` or `azimuth` outside `[-180, 180]`
- Invalid pressure level value passed to `pressure_level()`

```python
from openmeteopy.core.exceptions import ValidationError
from openmeteopy.api.forecast import ForecastAPI
from openmeteopy.params.forecast_vars import HourlyForecastVar

try:
    resp = ForecastAPI().get(
        (43.65, -79.38),
        hourly=[HourlyForecastVar.TEMPERATURE_2M],
        forecast_days=99,   # exceeds maximum of 16
    )
except ValidationError as e:
    print(f"Bad parameters: {e}")
```

## ConnectionError

Raised when meteopy cannot reach the OpenMeteo servers. Wraps `requests.exceptions.ConnectionError` and `requests.exceptions.Timeout`. Check network connectivity or the `timeout` parameter on the API client constructor.

```python
from openmeteopy.core.exceptions import ConnectionError as MeteoPyConnectionError
from openmeteopy.api.forecast import ForecastAPI
from openmeteopy.params.forecast_vars import HourlyForecastVar

try:
    # Short timeout to demonstrate
    api = ForecastAPI(timeout=1)
    resp = api.get(
        (43.65, -79.38),
        hourly=[HourlyForecastVar.TEMPERATURE_2M],
    )
except MeteoPyConnectionError as e:
    print(f"Network error: {e}")
```

> **Note:** `core.exceptions.ConnectionError` shadows Python's built-in `ConnectionError`. Use an alias (as shown above) or refer to it as `core.exceptions.ConnectionError` to avoid ambiguity.

## Comprehensive example

```python
from openmeteopy.api.forecast import ForecastAPI
from openmeteopy.params.forecast_vars import HourlyForecastVar
from openmeteopy.core.exceptions import (
    ValidationError,
    LocationNotFoundError,
    RateLimitError,
    ServerError,
    APIError,
    ConnectionError as MeteoPyConnectionError,
    MeteoPyError,
)

api = ForecastAPI()

try:
    resp = api.get(
        "Toronto",
        hourly=[HourlyForecastVar.TEMPERATURE_2M],
        timezone="America/Toronto",
    )
except ValidationError as e:
    print(f"Invalid parameters: {e}")
except LocationNotFoundError as e:
    print(f"Location not found: {e.query!r}")
except RateLimitError:
    print("Rate limited - retry after a delay.")
except ServerError as e:
    print(f"Server error HTTP {e.status_code}")
except APIError as e:
    print(f"API error HTTP {e.status_code}: {e.reason}")
except MeteoPyConnectionError as e:
    print(f"Cannot reach OpenMeteo: {e}")
except MeteoPyError as e:
    print(f"Unexpected meteopy error: {e}")
```
