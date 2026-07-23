# Flood API

**Endpoint URL:** `https://flood-api.open-meteo.com/v1/flood`

**Class:** `api.flood.FloodAPI`

## Overview

The Flood API provides **daily river discharge forecasts** from the Global Flood Awareness System (**GloFAS**), a joint initiative of the European Commission and the European Centre for Medium-Range Weather Forecasts (ECMWF). It models river flow across the globe based on hydrological modelling driven by NWP forecasts.

Key characteristics:

- Up to **210 days** of forecast lead time
- Daily resolution
- `daily` variables are **required**
- Ensemble mode returns individual discharge members for probabilistic analysis
- Includes pre-computed ensemble statistics (mean, median, percentiles)

```python
from openmeteopy.api.flood import FloodAPI

api = FloodAPI()
```

## `FloodAPI.get()`

| Parameter | Type | Default | Description |
|---|---|---|---|
| `location` | `tuple[float, float] \| list[float] \| str` | required | `(latitude, longitude)` or a place-name string. Should be near a river. |
| `daily` | `list[DailyFloodVars \| str]` | required | Daily flood variables. **Required.** |
| `past_days` | `int \| None` | `None` | Past days to include (0–92). |
| `forecast_days` | `int \| None` | `None` | Days ahead to forecast (1–210). |
| `start_date` | `str \| date \| None` | `None` | Explicit start date (`YYYY-MM-DD`). |
| `end_date` | `str \| date \| None` | `None` | Explicit end date. Required when `start_date` is set. |
| `models` | `list[FloodModels \| str] \| FloodModels \| str \| None` | `None` | Hydrological model(s) to use. |
| `ensemble` | `bool \| None` | `None` | When `True`, all ensemble member columns are returned. |

`ValidationError` is raised if `daily` is omitted.

## `DailyFloodVars`

| Member | API string | Description |
|---|---|---|
| `RIVER_DISCHARGE` | `"river_discharge"` | Deterministic or ensemble-mean river discharge (m³/s). |
| `RIVER_DISCHARGE_MEAN` | `"river_discharge_mean"` | Mean river discharge across ensemble members. |
| `RIVER_DISCHARGE_MEDIAN` | `"river_discharge_median"` | Median river discharge. |
| `RIVER_DISCHARGE_MIN` | `"river_discharge_min"` | Minimum discharge across ensemble members. |
| `RIVER_DISCHARGE_MAX` | `"river_discharge_max"` | Maximum discharge across ensemble members. |
| `RIVER_DISCHARGE_P25` | `"river_discharge_p25"` | 25th percentile of ensemble discharge. |
| `RIVER_DISCHARGE_P75` | `"river_discharge_p75"` | 75th percentile of ensemble discharge. |

## Ensemble mode

Setting `ensemble=True` adds individual ensemble member columns to the `daily` section of the response (e.g. `river_discharge_member01`, `river_discharge_member02`, …). This enables full probabilistic analysis of river flow scenarios.

Use `ensemble=False` or omit the parameter to receive only the deterministic or statistical summary variables listed above.

## `FloodModels`

| Member | API string | Description |
|---|---|---|
| `SEAMLESS_V4` | `"seamless_v4"` | GloFAS v4 seamless blend (default). |
| `FORECAST_V4` | `"forecast_v4"` | GloFAS v4 forecast component. |
| `CONSOLIDATED_V4` | `"consolidated_v4"` | GloFAS v4 consolidated (reanalysis-quality). |
| `SEAMLESS_V3` | `"seamless_v3"` | GloFAS v3 seamless blend. |
| `FORECAST_V3` | `"forecast_v3"` | GloFAS v3 forecast component. |
| `CONSOLIDATED_V3` | `"consolidated_v3"` | GloFAS v3 consolidated. |

## Code examples

### River discharge forecast for Vienna (Danube)

```python
from openmeteopy.api.flood import FloodAPI
from openmeteopy.params.flood_vars import DailyFloodVars

api = FloodAPI()
resp = api.get(
    (48.20, 16.37),   # Vienna, on the Danube
    daily=[
        DailyFloodVars.RIVER_DISCHARGE,
        DailyFloodVars.RIVER_DISCHARGE_MAX,
        DailyFloodVars.RIVER_DISCHARGE_MIN,
    ],
    forecast_days=30,
)

df = resp.to_pandas("daily")
print(df.head(10))
```

### Probabilistic flood risk with ensemble percentiles

```python
from openmeteopy.api.flood import FloodAPI
from openmeteopy.params.flood_vars import DailyFloodVars, FloodModels

api = FloodAPI()
resp = api.get(
    (48.20, 16.37),
    daily=[
        DailyFloodVars.RIVER_DISCHARGE_MEDIAN,
        DailyFloodVars.RIVER_DISCHARGE_P25,
        DailyFloodVars.RIVER_DISCHARGE_P75,
        DailyFloodVars.RIVER_DISCHARGE_MAX,
    ],
    models=FloodModels.SEAMLESS_V4,
    forecast_days=90,
)

df = resp.to_pandas("daily")
# Plot interquartile range as a band
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.fill_between(df.index, df["river_discharge_p25"], df["river_discharge_p75"], alpha=0.3, label="IQR")
ax.plot(df.index, df["river_discharge_median"], label="Median")
ax.plot(df.index, df["river_discharge_max"], linestyle="--", label="Max")
ax.set_ylabel("River discharge (m³/s)")
ax.legend()
plt.show()
```

### Full ensemble members (all columns)

```python
from openmeteopy.api.flood import FloodAPI
from openmeteopy.params.flood_vars import DailyFloodVars

api = FloodAPI()
resp = api.get(
    (48.20, 16.37),
    daily=[DailyFloodVars.RIVER_DISCHARGE],
    ensemble=True,
    forecast_days=60,
)

df = resp.to_pandas("daily")
# Columns: river_discharge_member01, river_discharge_member02, ...
ensemble_cols = [c for c in df.columns if "member" in c]
print(f"Number of ensemble members: {len(ensemble_cols)}")
print(df[ensemble_cols].head())
```

### Long-range 210-day outlook

```python
from openmeteopy.api.flood import FloodAPI
from openmeteopy.params.flood_vars import DailyFloodVars

api = FloodAPI()
resp = api.get(
    (30.06, 31.25),   # Cairo, on the Nile
    daily=[
        DailyFloodVars.RIVER_DISCHARGE_MEAN,
        DailyFloodVars.RIVER_DISCHARGE_P25,
        DailyFloodVars.RIVER_DISCHARGE_P75,
    ],
    forecast_days=210,
)

resp.to_csv("nile_cairo_210day.csv", section="daily")
```
