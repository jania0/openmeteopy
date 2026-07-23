# WeatherResponse

`WeatherResponse` wraps the raw JSON body returned by any OpenMeteo weather endpoint (Forecast, Historical, Ensemble, Climate, Marine, Air Quality, Satellite Radiation, Flood, and Seasonal). Every API `.get()` call returns one.

```python
from openmeteopy.core.response import WeatherResponse
```

## Attributes

### Location and metadata

| Attribute | Type | Description |
|---|---|---|
| `raw` | `dict` | The unmodified JSON dict as returned by the API. |
| `latitude` | `float \| None` | Snapped grid latitude actually used by the model (may differ slightly from the requested value). |
| `longitude` | `float \| None` | Snapped grid longitude actually used by the model. |
| `elevation` | `float \| None` | Grid cell elevation in metres above sea level. |
| `generationtime_ms` | `float \| None` | Server-side generation time in milliseconds. |
| `utc_offset_seconds` | `float \| None` | UTC offset for the requested timezone, in seconds. |
| `timezone` | `str \| None` | tz database identifier used for the response, e.g. `"America/Toronto"`. |
| `timezone_abbreviation` | `str \| None` | Short timezone label, e.g. `"EST"`. |

### Data sections

| Attribute | Type | Description |
|---|---|---|
| `hourly` | `dict` | Hourly data keyed by variable name. Always contains `"time"` as a list of ISO 8601 strings (or Unix timestamps if `timeformat="unixtime"`). |
| `hourly_units` | `dict` | Unit label for each key in `hourly`, e.g. `{"temperature_2m": "°C"}`. |
| `minutely_15` | `dict` | 15-minute interval data, same structure as `hourly`. |
| `minutely_15_units` | `dict` | Unit labels for `minutely_15` variables. |
| `daily` | `dict` | Daily aggregate data keyed by variable name. |
| `daily_units` | `dict` | Unit labels for `daily` variables. |
| `current` | `dict` | Current-conditions snapshot. Contains `"time"` and `"interval"` in addition to variable keys. |
| `current_units` | `dict` | Unit labels for `current` variables. |

## Presence check methods

These return `True` only when the section was requested **and** contains at least one time entry.

| Method | Returns | Description |
|---|---|---|
| `has_hourly()` | `bool` | `True` if `hourly["time"]` is non-empty. |
| `has_daily()` | `bool` | `True` if `daily["time"]` is non-empty. |
| `has_minutely_15()` | `bool` | `True` if `minutely_15["time"]` is non-empty. |
| `has_current()` | `bool` | `True` if `current["time"]` is non-empty. |

## Variable name helpers

These return the list of variable names (excluding the `"time"` key) for each data section.

| Method | Returns | Description |
|---|---|---|
| `get_hourly()` | `list[str]` | Hourly variable names, excluding `"time"`. |
| `get_daily()` | `list[str]` | Daily variable names, excluding `"time"`. |
| `get_minutely_15()` | `list[str]` | 15-minute variable names, excluding `"time"`. |
| `get_current()` | `list[str]` | Current variable names, excluding `"time"` and `"interval"`. |

## Conversion methods

### `to_dict()`

Returns the raw JSON dict exactly as received from the API. No transformation is applied.

```python
data = resp.to_dict()
print(data["hourly"]["temperature_2m"][:5])
```

### `to_pandas(section="hourly")`

Converts a data section to a `pandas.DataFrame` indexed by `DatetimeIndex`.

**Parameters:**

| Parameter | Type | Default | Description |
|---|---|---|---|
| `section` | `str` | `"hourly"` | One of `"hourly"`, `"daily"`, `"minutely_15"`, or `"current"`. |

**Returns:** `pd.DataFrame` - indexed by `time` as `DatetimeIndex` for time-series sections; a single-row DataFrame for `"current"`.

**Raises:**
- `ImportError` if pandas is not installed.
- `ValueError` if the requested section contains no data.

```python
from openmeteopy.api.forecast import ForecastAPI
from openmeteopy.params.forecast_vars import HourlyForecastVar, DailyForecastVar

api = ForecastAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[HourlyForecastVar.TEMPERATURE_2M, HourlyForecastVar.PRECIPITATION],
    daily=[DailyForecastVar.TEMPERATURE_2M_MAX],
    timezone="America/Toronto",
)

# Hourly DataFrame
hourly_df = resp.to_pandas("hourly")
print(hourly_df.head())
#                      temperature_2m  precipitation
# time
# 2024-07-01 00:00:00            18.3            0.0
# 2024-07-01 01:00:00            17.8            0.0
# ...

# Daily DataFrame
daily_df = resp.to_pandas("daily")
print(daily_df)
```

### `to_numpy(section="hourly")`

Converts a data section to a `dict` of `numpy.ndarray` objects.

- The `"time"` key is returned as `numpy.datetime64[s]`.
- All other keys are returned as `float64` arrays.

**Parameters:** same as `to_pandas()`.

**Returns:** `dict[str, numpy.ndarray]`

**Raises:**
- `ImportError` if numpy is not installed.
- `ValueError` if the requested section contains no data.

```python
import numpy as np

arrays = resp.to_numpy("hourly")

time = arrays["time"]          # dtype: datetime64[s]
temp = arrays["temperature_2m"]  # dtype: float64

# Compute daily mean from hourly data manually
print(f"Mean temperature: {np.nanmean(temp):.1f} °C")
print(f"Max temperature:  {np.nanmax(temp):.1f} °C")
```

### `to_csv(filepath, section="hourly")`

Writes a data section to a CSV file using pandas. Equivalent to `resp.to_pandas(section).to_csv(filepath)`.

**Parameters:**

| Parameter | Type | Description |
|---|---|---|
| `filepath` | `str` | Destination path for the CSV file. |
| `section` | `str` | One of `"hourly"`, `"daily"`, `"minutely_15"`, or `"current"`. Default: `"hourly"`. |

**Raises:** `ImportError` if pandas is not installed; `ValueError` if the section is empty.

```python
resp.to_csv("toronto_hourly.csv", section="hourly")
resp.to_csv("toronto_daily.csv", section="daily")
```

### `to_excel(filepath, section="hourly")`

Writes a data section to an Excel `.xlsx` file. Requires `openpyxl` (`pip install openpyxl`).

**Parameters:** same as `to_csv()`.

**Raises:** `ImportError` if pandas or openpyxl is not installed; `ValueError` if the section is empty.

```python
resp.to_excel("toronto_forecast.xlsx", section="hourly")
```

### xarray: `to_dataset()` and `to_dataset_all()`

xarray conversion is available via the standalone formatters module (requires `pip install xarray numpy`).

**`to_dataset(response, section="hourly")`** converts one section to an `xr.Dataset` with a `"time"` coordinate and one data variable per field. Location and timezone metadata are stored in `dataset.attrs`.

```python
from openmeteopy.formatters import to_dataset

ds = to_dataset(resp, section="hourly")
# <xarray.Dataset>
# Dimensions:  (time: 168)
# Coordinates:
#   * time     (time) datetime64[s] ...
# Data variables:
#     temperature_2m  (time) float64 ...
# Attributes:
#     latitude:   43.65
#     longitude:  -79.38
#     timezone:   America/Toronto

print(ds["temperature_2m"].values)
```

**`to_dataset_all(response)`** merges all available sections into a single Dataset. If the same variable name appears in more than one section, it is prefixed with the section name (e.g. `hourly_temperature_2m`) to avoid collisions. Each section gets its own time coordinate (`time`, `time_daily`, etc.).

```python
from openmeteopy.formatters.xarray_fmt import to_dataset_all

ds = to_dataset_all(resp)
```

**Raises:** `ImportError` if xarray or numpy is not installed; `ValueError` if the requested section contains no data.

---

## String representation

`repr(resp)` gives a compact summary:

```
WeatherResponse(loc=43.6500,-79.3800; hourly×168, daily×7)
```

## Complete example

```python
from openmeteopy.api.forecast import ForecastAPI
from openmeteopy.params.forecast_vars import HourlyForecastVar, DailyForecastVar, CurrentForecastVar

api = ForecastAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[HourlyForecastVar.TEMPERATURE_2M, HourlyForecastVar.WIND_SPEED_10M],
    daily=[DailyForecastVar.PRECIPITATION_SUM],
    current=[CurrentForecastVar.TEMPERATURE_2M, CurrentForecastVar.WEATHER_CODE],
    timezone="America/Toronto",
)

# Check what sections came back
print(resp.has_hourly())      # True
print(resp.has_daily())       # True
print(resp.has_current())     # True

# List variable names per section
print(resp.get_hourly())      # ['temperature_2m', 'wind_speed_10m']
print(resp.get_daily())       # ['precipitation_sum']
print(resp.get_current())     # ['temperature_2m', 'weather_code']

# Location metadata
print(resp.latitude, resp.longitude)
print(resp.timezone)

# Access raw values
current_temp = resp.current["temperature_2m"]
print(f"Current temperature: {current_temp} {resp.current_units['temperature_2m']}")

# pandas export
df = resp.to_pandas("hourly")
df["temperature_2m"].plot(title="Toronto 7-day temperature forecast")

# numpy export
arrays = resp.to_numpy("daily")
import numpy as np
print(f"Total precipitation: {np.nansum(arrays['precipitation_sum']):.1f} mm")
```
