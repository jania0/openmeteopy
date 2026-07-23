# Ensemble Forecast API

**Endpoint URL:** `https://ensemble-api.open-meteo.com/v1/ensemble`

**Class:** `api.ensemble.EnsembleAPI`

## Overview

The Ensemble Forecast API provides **probabilistic** weather forecasts by combining output from multiple members of an ensemble NWP model. Rather than a single deterministic forecast, each member represents one plausible evolution of the atmosphere, giving you a distribution of possible outcomes.

Key characteristics:

- Up to **35 days** of forecast lead time (depending on model)
- Hourly and daily resolutions
- **`models` is required** - no default model is applied
- Spread variables (standard deviation across members) are available for many variables

```python
from pyopenmeteo.api.ensemble import EnsembleAPI

api = EnsembleAPI()
```

## `EnsembleAPI.get()`

| Parameter | Type | Default | Description |
|---|---|---|---|
| `location` | `tuple[float, float] \| list[float] \| str` | required | `(latitude, longitude)` or a place-name string. |
| `hourly` | `list[HourlyEnsembleVars \| str] \| None` | `None` | Hourly variables to request. |
| `daily` | `list[DailyEnsembleVars \| str] \| None` | `None` | Daily aggregate variables to request. |
| `models` | `list[EnsembleModels \| str] \| EnsembleModels \| str` | required | Ensemble model(s) to use. **Required.** |
| `temperature_unit` | `TemperatureUnit \| str \| None` | `celsius` | `"celsius"` or `"fahrenheit"`. |
| `wind_speed_unit` | `WindSpeedUnit \| str \| None` | `kmh` | `"kmh"`, `"ms"`, `"mph"`, or `"kn"`. |
| `precipitation_unit` | `PrecipitationUnit \| str \| None` | `mm` | `"mm"` or `"inch"`. |
| `timeformat` | `TimeFormat \| str \| None` | `iso8601` | `"iso8601"` or `"unixtime"`. |
| `timezone` | `str \| None` | `None` | tz database string or `"auto"`. |
| `past_days` | `int \| None` | `None` | Past days to include (0–92). |
| `forecast_days` | `int \| None` | `None` | Days ahead to forecast (1–35). |
| `past_hours` | `int \| None` | `None` | Past hours to include (alternative to `past_days`). |
| `forecast_hours` | `int \| None` | `None` | Hours ahead to forecast. |
| `start_date` | `str \| date \| None` | `None` | Explicit start date (`YYYY-MM-DD`). |
| `end_date` | `str \| date \| None` | `None` | Explicit end date. Required when `start_date` is set. |
| `cell_selection` | `CellSelection \| str \| None` | `land` | `"land"`, `"sea"`, or `"nearest"`. |

At least one of `hourly` or `daily` must be supplied. Omitting `models` raises `ValidationError`.

## `EnsembleModels`

### Full ensemble models (all members)

| Member | API string | Description |
|---|---|---|
| `ICON_SEAMLESS_EPS` | `"icon_seamless_eps"` | DWD ICON ensemble, seamless blend |
| `ICON_GLOBAL_EPS` | `"icon_global_eps"` | DWD ICON Global ensemble |
| `ICON_EU_EPS` | `"icon_eu_eps"` | DWD ICON EU ensemble |
| `ICON_D2_EPS` | `"icon_d2_eps"` | DWD ICON D2 ensemble |
| `ECMWF_IFS025_ENSEMBLE` | `"ecmwf_ifs025_ensemble"` | ECMWF IFS ENS at 0.25° |
| `ECMWF_AIFS025_ENSEMBLE` | `"ecmwf_aifs025_ensemble"` | ECMWF AI-based IFS ensemble |
| `GEM_GLOBAL_ENSEMBLE` | `"gem_global_ensemble"` | Canadian GEM global ensemble |
| `BOM_ACCESS_GLOBAL_ENSEMBLE` | `"bom_access_global_ensemble"` | Australian ACCESS-GE |
| `NCEP_GEFS_SEAMLESS` | `"ncep_gefs_seamless"` | NCEP GEFS seamless |
| `NCEP_GEFS025` | `"ncep_gefs025"` | NCEP GEFS at 0.25° |
| `NCEP_GEFS05` | `"ncep_gefs05"` | NCEP GEFS at 0.5° |
| `NCEP_AIGEFS025` | `"ncep_aigefs025"` | NCEP AI-based GEFS |
| `UKMO_GLOBAL_ENSEMBLE_20KM` | `"ukmo_global_ensemble_20km"` | UK Met Office global ensemble |
| `UKMO_UK_ENSEMBLE_2KM` | `"ukmo_uk_ensemble_2km"` | UK Met Office UK ensemble |
| `METEOSWISS_ICON_CH1_ENSEMBLE` | `"meteoswiss_icon_ch1_ensemble"` | MeteoSwiss ICON CH1 ensemble |
| `METEOSWISS_ICON_CH2_ENSEMBLE` | `"meteoswiss_icon_ch2_ensemble"` | MeteoSwiss ICON CH2 ensemble |

### Ensemble mean models

Pre-computed ensemble means are available for all of the above. Members are prefixed with `DWD_`, `NCEP_`, `ECMWF_`, `CMC_`, `BOM_`, `UKMO_`, or `METEOSWISS_` and suffixed with `_ENSEMBLE_MEAN`. For example: `ECMWF_IFS025_ENSEMBLE_MEAN`, `NCEP_GEFS025_ENSEMBLE_MEAN`, `DWD_ICON_EPS_ENSEMBLE_MEAN_SEAMLESS`.

## `HourlyEnsembleVars`

Covers the full suite of atmospheric variables: temperature, humidity, dew point, apparent temperature, precipitation, wind (10m–120m), soil temperature and moisture, cloud cover, pressure, visibility, ET₀, UV index, CAPE, convective inhibition, freezing level, sunshine duration, and all solar radiation variables.

**Spread variables** are suffixed with `_spread` and give the standard deviation across ensemble members. Every main variable listed above has a corresponding spread counterpart (e.g. `TEMPERATURE_2M_SPREAD`, `WIND_SPEED_10M_SPREAD`, `PRECIPITATION_SPREAD`, `GLOBAL_TILTED_IRRADIANCE_SPREAD`).

## `DailyEnsembleVars`

Daily aggregates: temperature (mean/min/max), apparent temperature, wind speed and gusts, cloud cover, precipitation, rain, snow, pressure, relative humidity, CAPE, dew point, ET₀, shortwave radiation.

## Spread variables

Requesting a spread variable alongside its mean gives you a confidence interval. The spread represents one standard deviation (±1σ) of the ensemble distribution.

```python
from pyopenmeteo.params.ensemble_vars import HourlyEnsembleVars

hourly=[
    HourlyEnsembleVars.TEMPERATURE_2M,
    HourlyEnsembleVars.TEMPERATURE_2M_SPREAD,
]
```

## Code example

```python
from pyopenmeteo.api.ensemble import EnsembleAPI
from pyopenmeteo.params.ensemble_vars import HourlyEnsembleVars, DailyEnsembleVars, EnsembleModels

api = EnsembleAPI()

resp = api.get(
    (43.65, -79.38),
    hourly=[
        HourlyEnsembleVars.TEMPERATURE_2M,
        HourlyEnsembleVars.TEMPERATURE_2M_SPREAD,
        HourlyEnsembleVars.PRECIPITATION,
        HourlyEnsembleVars.PRECIPITATION_SPREAD,
    ],
    daily=[
        DailyEnsembleVars.TEMPERATURE_2M_MAX,
        DailyEnsembleVars.TEMPERATURE_2M_MIN,
        DailyEnsembleVars.PRECIPITATION_SUM,
    ],
    models=EnsembleModels.ECMWF_IFS025_ENSEMBLE,
    forecast_days=15,
    timezone="America/Toronto",
)

df = resp.to_pandas("hourly")

# Compute 90% confidence interval from the spread (approx. ±1.645σ for 90%)
df["temp_low"]  = df["temperature_2m"] - 1.645 * df["temperature_2m_spread"]
df["temp_high"] = df["temperature_2m"] + 1.645 * df["temperature_2m_spread"]

print(df[["temperature_2m", "temp_low", "temp_high"]].head(24))

# Daily summary
daily_df = resp.to_pandas("daily")
print(daily_df.head())
```

### Using multiple ensemble models

```python
resp = api.get(
    (43.65, -79.38),
    hourly=[HourlyEnsembleVars.TEMPERATURE_2M],
    models=[
        EnsembleModels.ICON_SEAMLESS_EPS,
        EnsembleModels.NCEP_GEFS_SEAMLESS,
    ],
    forecast_days=10,
    timezone="America/Toronto",
)
```
