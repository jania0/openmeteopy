# Historical Weather API

**Endpoint URL:** `https://archive-api.open-meteo.com/v1/archive`

**Classes:** `api.historical.HistoricalAPI`, `api.historical.HistoricalForecastAPI`

## Overview

The Historical Weather API gives access to ERA5 reanalysis data from **1940** to approximately **5 days before today**. ERA5 is produced by the European Centre for Medium-Range Weather Forecasts (ECMWF) and covers the entire globe at 25 km resolution. It is the most widely used reanalysis dataset in climate science and operational meteorology.

A date range is **required** for both classes - unlike the Forecast API there is no default window.

```python
from openmeteopy.api.historical import HistoricalAPI, HistoricalForecastAPI
```

## HistoricalAPI

General-purpose historical weather client. Uses ERA5 / ERA5-Land by default but supports multiple reanalysis backends.

### `HistoricalAPI.get()`

| Parameter | Type | Default | Description |
|---|---|---|---|
| `location` | `tuple[float, float] \| list[float] \| str` | required | `(latitude, longitude)` or a place-name string. |
| `hourly` | `list[HourlyArchiveVars \| str] \| None` | `None` | Hourly variables to request. |
| `daily` | `list[DailyArchiveVars \| str] \| None` | `None` | Daily aggregate variables to request. |
| `start_date` | `str \| date` | required | Start of the date range (`YYYY-MM-DD`). |
| `end_date` | `str \| date` | required | End of the date range (`YYYY-MM-DD`). |
| `temperature_unit` | `TemperatureUnit \| str \| None` | `celsius` | `"celsius"` or `"fahrenheit"`. |
| `wind_speed_unit` | `WindSpeedUnit \| str \| None` | `kmh` | `"kmh"`, `"ms"`, `"mph"`, or `"kn"`. |
| `precipitation_unit` | `PrecipitationUnit \| str \| None` | `mm` | `"mm"` or `"inch"`. |
| `timeformat` | `TimeFormat \| str \| None` | `iso8601` | `"iso8601"` or `"unixtime"`. |
| `timezone` | `str \| None` | `None` | tz database string or `"auto"`. |
| `models` | `list[ArchiveModels \| str] \| ArchiveModels \| str \| None` | `None` | Reanalysis model(s) to use. |
| `cell_selection` | `CellSelection \| str \| None` | `land` | `"land"`, `"sea"`, or `"nearest"`. |

At least one of `hourly` or `daily` must be supplied, and both `start_date` and `end_date` are required.

## HistoricalForecastAPI

A thin subclass of `HistoricalAPI` that defaults to the ECMWF IFS analysis long-window model (`ecmwf_ifs_analysis_long_window`). This model provides near-realtime reanalysis coverage with shorter latency than ERA5. All parameters are identical to `HistoricalAPI.get()`; the `models` parameter can still be overridden.

```python
api = HistoricalForecastAPI()
# Equivalent to HistoricalAPI(models="ecmwf_ifs_analysis_long_window") by default
```

## ERA5 dataset notes

- **Coverage:** 1940-01-01 to approximately 5 days before the current date.
- **Resolution:** ~25 km horizontal, 1-hour temporal.
- **ERA5-Land:** Land-only subset at ~9 km, available from 1950.
- **ERA5 Ensemble:** 10-member ensemble spread variables are available for quantifying ERA5 uncertainty (see below).
- **CERRA:** European regional reanalysis at ~5.5 km, covers 1984–2021 over Europe.

## ERA5 ensemble spread variables

When using `ArchiveModels.ERA5_ENSEMBLE`, a set of `_spread` variables is available in `HourlyArchiveVars`. These represent the standard deviation across the 10 ERA5 ensemble members and indicate reanalysis uncertainty.

Examples: `TEMPERATURE_2M_SPREAD`, `PRECIPITATION_SPREAD`, `WIND_SPEED_10M_SPREAD`, `SHORTWAVE_RADIATION_SPREAD`, `SOIL_TEMPERATURE_0_TO_7CM_SPREAD`, and many more.

## Variable enums

### `HourlyArchiveVars`

Covers: temperature, humidity, dew point, apparent temperature, precipitation (rain, snow), wind (10m, 100m), cloud cover, pressure, ET₀, soil temperature and moisture, boundary layer height, UV/sunshine, albedo, and all solar radiation variables. ERA5 ensemble spread variables are a subset appended with `_spread`.

### `DailyArchiveVars`

Comprehensive daily aggregates: temperature (mean/max/min), precipitation, wind, cloud cover, ET₀, dew point, surface/MSL pressure, wet-bulb temperature, vapour pressure deficit, soil moisture and temperature at all levels.

### `ArchiveModels`

| Member | API string | Notes |
|---|---|---|
| `BEST_MATCH` | `"best_match"` | Automatic model selection. |
| `ECMWF_IFS` | `"ecmwf_ifs"` | ECMWF IFS deterministic. |
| `ECMWF_IFS_ANALYSIS_LONG_WINDOW` | `"ecmwf_ifs_analysis_long_window"` | Near-realtime; used by `HistoricalForecastAPI`. |
| `ERA5_SEAMLESS` | `"era5_seamless"` | ERA5 + ERA5-Land blend. |
| `ERA5` | `"era5"` | ERA5 at 25 km. |
| `ERA5_LAND` | `"era5_land"` | ERA5-Land at 9 km, land only. |
| `ERA5_ENSEMBLE` | `"era5_ensemble"` | 10-member ERA5 ensemble (enables spread variables). |
| `CERRA` | `"cerra"` | European regional reanalysis (~5.5 km, 1984–2021). |

## Code examples

### Monthly temperature record for 2023

```python
from openmeteopy.api.historical import HistoricalAPI
from openmeteopy.params.archive_vars import HourlyArchiveVars, DailyArchiveVars

api = HistoricalAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[HourlyArchiveVars.TEMPERATURE_2M],
    daily=[DailyArchiveVars.TEMPERATURE_2M_MAX, DailyArchiveVars.TEMPERATURE_2M_MIN],
    start_date="2023-01-01",
    end_date="2023-12-31",
    timezone="America/Toronto",
)

df = resp.to_pandas("daily")
print(df["temperature_2m_max"].resample("ME").mean())
```

### Fetch ERA5 ensemble spread for uncertainty quantification

```python
from openmeteopy.api.historical import HistoricalAPI
from openmeteopy.params.archive_vars import HourlyArchiveVars, ArchiveModels

api = HistoricalAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[
        HourlyArchiveVars.TEMPERATURE_2M,
        HourlyArchiveVars.TEMPERATURE_2M_SPREAD,
    ],
    models=ArchiveModels.ERA5_ENSEMBLE,
    start_date="2020-07-01",
    end_date="2020-07-31",
    timezone="America/Toronto",
)

df = resp.to_pandas("hourly")
df["temp_lower"] = df["temperature_2m"] - df["temperature_2m_spread"]
df["temp_upper"] = df["temperature_2m"] + df["temperature_2m_spread"]
print(df[["temperature_2m", "temp_lower", "temp_upper"]].head())
```

### Near-realtime reanalysis with HistoricalForecastAPI

```python
from openmeteopy.api.historical import HistoricalForecastAPI
from openmeteopy.params.archive_vars import HourlyArchiveVars

api = HistoricalForecastAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[
        HourlyArchiveVars.TEMPERATURE_2M,
        HourlyArchiveVars.PRECIPITATION,
        HourlyArchiveVars.WIND_SPEED_10M,
    ],
    start_date="2024-06-01",
    end_date="2024-06-07",
    timezone="America/Toronto",
)

resp.to_csv("recent_analysis.csv", section="hourly")
```

### Long-period solar radiation climatology

```python
from openmeteopy.api.historical import HistoricalAPI
from openmeteopy.params.archive_vars import DailyArchiveVars

api = HistoricalAPI()
resp = api.get(
    (43.65, -79.38),
    daily=[DailyArchiveVars.SHORTWAVE_RADIATION_SUM, DailyArchiveVars.SUNSHINE_DURATION],
    start_date="1990-01-01",
    end_date="2023-12-31",
)

df = resp.to_pandas("daily")
monthly = df["shortwave_radiation_sum"].resample("ME").mean()
print(monthly)
```
