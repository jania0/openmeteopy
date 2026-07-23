# Seasonal Forecast API

**Endpoint URL:** `https://seasonal-api.open-meteo.com/v1/seasonal`

**Class:** `api.seasonal.SeasonalAPI`

## Overview

The Seasonal Forecast API provides long-range probabilistic outlooks from **Copernicus Climate Change Service (C3S)** seasonal forecast systems, with lead times of up to approximately **9 months**. Seasonal forecasts are based on ECMWF ensemble systems and give probability information about climate anomalies at monthly and seasonal timescales.

Four time resolutions are supported:

- **Hourly** - subdaily atmospheric variables per ensemble member
- **Daily** - daily aggregates with min/mean/max statistics
- **Weekly** - weekly summaries including the Extreme Forecast Index (EFI)
- **Monthly** - month-by-month aggregates and anomalies

```python
from pyopenmeteo.api.seasonal import SeasonalAPI

api = SeasonalAPI()
```

> **Note:** Seasonal API files (`api/seasonal.py`) are not yet present in the repository, but the variable enums and models are defined in `params/seasonal_vars.py`. The documentation below reflects the intended interface.

## `SeasonalAPI.get()` - expected parameters

| Parameter | Type | Description |
|---|---|---|
| `location` | `tuple[float, float] \| list[float] \| str` | `(latitude, longitude)` or a place-name string. |
| `hourly` | `list[HourlySeasonalVars \| str] \| None` | Hourly variables. |
| `daily` | `list[DailySeasonalVars \| str] \| None` | Daily aggregate variables. |
| `weekly` | `list[WeeklySeasonalVars \| str] \| None` | Weekly summary variables (includes EFI). |
| `monthly` | `list[MonthlySeasonalVars \| str] \| None` | Monthly aggregate and anomaly variables. |
| `models` | `list[SeasonalModels \| str] \| SeasonalModels \| str \| None` | Seasonal model(s) to use. |
| `start_date` | `str \| date \| None` | Explicit start date (`YYYY-MM-DD`). |
| `end_date` | `str \| date \| None` | Explicit end date. |
| `temperature_unit` | `TemperatureUnit \| str \| None` | `"celsius"` or `"fahrenheit"`. |
| `wind_speed_unit` | `WindSpeedUnit \| str \| None` | `"kmh"`, `"ms"`, `"mph"`, or `"kn"`. |
| `precipitation_unit` | `PrecipitationUnit \| str \| None` | `"mm"` or `"inch"`. |
| `timezone` | `str \| None` | tz database string or `"auto"`. |

## `SeasonalModels`

| Member | API string | Description |
|---|---|---|
| `ECMWF_SEASONAL_SEAMLESS` | `"ecmwf_seasonal_seamless"` | ECMWF SEAS5 + EC-46 seamless blend |
| `ECMWF_SEAS5` | `"ecmwf_seas5"` | ECMWF SEAS5 (51 members, 7 months) |
| `ECMWF_EC46` | `"ecmwf_ec46"` | ECMWF Extended-range (51 members, 46 days) |
| `ECMWF_SEASONAL_ENSEMBLE_MEAN_SEAMLESS` | `"ecmwf_seasonal_ensemble_mean_seamless"` | Pre-computed ensemble mean, seamless |
| `ECMWF_SEAS5_ENSEMBLE_MEAN` | `"ecmwf_seas5_ensemble_mean"` | SEAS5 ensemble mean |
| `ECMWF_EC46_ENSEMBLE_MEAN` | `"ecmwf_ec46_ensemble_mean"` | EC-46 ensemble mean |

## `HourlySeasonalVars` (class name in params: `HourlyVars`)

Subdaily atmospheric variables per ensemble member: temperature (2m, min/max), dew point, relative humidity, apparent temperature, ET₀, vapour pressure deficit, MSL pressure, weather code, precipitation (total, rain, snow, showers), wave variables, cloud cover, sunshine duration, wind (10m/100m/200m), sea surface temperature, and solar radiation variables (shortwave, direct, diffuse, DNI, GTI, terrestrial - including instant and spread variants).

## `DailySeasonalVars`

Comprehensive daily statistics:

- Temperature (2m mean/min/max), apparent temperature (mean/min/max), wet-bulb temperature (mean/min/max)
- Relative humidity (mean/min/max), dew point (mean/min/max), vapour pressure deficit (max mean/min/max)
- Precipitation (sum), rain sum, showers sum, snowfall (sum, water equivalent sum)
- Pressure MSL (mean/min/max), surface pressure (mean/min/max)
- Sea surface temperature (mean/min/max)
- Cloud cover (mean/min/max)
- ET₀ (sum), shortwave radiation sum
- Sunrise, sunset, weather code
- Wind speed at 10m/100m/200m (mean/min/max), wind gusts (mean/min/max), dominant wind directions
- Soil temperature and moisture at all standard depths (mean)

## `WeeklySeasonalVars`

Weekly summaries and anomalies relative to climatology:

**Mean/anomaly pairs:** temperature 2m, temperature max/min (6h), dew point, soil temperature (0–7cm), precipitation, snowfall, snow depth, pressure MSL, sea surface temperature, sunshine duration, cloud cover, wind speed (10m/100m), wind direction (10m/100m), snow density, snow depth water equivalent, snowfall water equivalent, total column integrated water vapour.

**Extreme Forecast Index (EFI):** The EFI measures how unusual the ensemble forecast is relative to the model climatology. Values near +1 indicate an extremely warm/wet event; values near -1 indicate an extremely cold/dry event.

| Member | API string | Description |
|---|---|---|
| `TEMPERATURE_2M_EFI` | `"temperature_2m_efi"` | Temperature EFI |
| `TEMPERATURE_2M_SOT10` | `"temperature_2m_sot10"` | Shift of tails (cold, 10th pct) |
| `TEMPERATURE_2M_SOT90` | `"temperature_2m_sot90"` | Shift of tails (warm, 90th pct) |
| `TEMPERATURE_2M_ANOMALY_GT0` | `"temperature_2m_anomaly_gt0"` | Prob. of anomaly > 0 °C |
| `TEMPERATURE_2M_ANOMALY_GT1` | `"temperature_2m_anomaly_gt1"` | Prob. of anomaly > 1 °C |
| `TEMPERATURE_2M_ANOMALY_GT2` | `"temperature_2m_anomaly_gt2"` | Prob. of anomaly > 2 °C |
| `PRECIPITATION_EFI` | `"precipitation_efi"` | Precipitation EFI |
| `PRECIPITATION_SOT90` | `"precipitation_sot90"` | Precipitation SOT (wet, 90th pct) |
| `PRECIPITATION_ANOMALY_GT0` | `"precipitation_anomaly_gt0"` | Prob. precipitation above normal |

## `MonthlySeasonalVars`

Monthly means and anomalies for all key variables: temperature (2m, max24h, min24h), dew point, precipitation, showers, snowfall, snow depth, cloud cover, sunshine duration, shortwave radiation, pressure MSL, sea surface temperature, wind speed (10m), wind gusts, soil temperature and moisture (all depths), runoff, evapotranspiration, snow density, snow depth water equivalent, total column water vapour, sea ice cover, longwave radiation, albedo, latent heat flux, sensible heat flux.

## Code examples

### 6-month temperature outlook

```python
from pyopenmeteo.api.seasonal import SeasonalAPI
from pyopenmeteo.params.seasonal_vars import MonthlySeasonalVars, SeasonalModels

api = SeasonalAPI()
resp = api.get(
    (43.65, -79.38),
    monthly=[
        MonthlySeasonalVars.TEMPERATURE_2M_MEAN,
        MonthlySeasonalVars.TEMPERATURE_2M_ANOMALY,
        MonthlySeasonalVars.PRECIPITATION_MEAN,
        MonthlySeasonalVars.PRECIPITATION_ANOMALY,
    ],
    models=SeasonalModels.ECMWF_SEAS5,
    timezone="America/Toronto",
)

df = resp.to_pandas("monthly")
print(df[["temperature_2m_mean", "temperature_2m_anomaly"]].head(6))
```

### Weekly EFI for early warning

```python
from pyopenmeteo.api.seasonal import SeasonalAPI
from pyopenmeteo.params.seasonal_vars import WeeklySeasonalVars, SeasonalModels

api = SeasonalAPI()
resp = api.get(
    (43.65, -79.38),
    weekly=[
        WeeklySeasonalVars.TEMPERATURE_2M_EFI,
        WeeklySeasonalVars.TEMPERATURE_2M_ANOMALY,
        WeeklySeasonalVars.PRECIPITATION_EFI,
        WeeklySeasonalVars.PRECIPITATION_ANOMALY,
    ],
    models=SeasonalModels.ECMWF_SEASONAL_SEAMLESS,
    timezone="America/Toronto",
)

df = resp.to_pandas("weekly")
print(df)
```

### Daily seasonal forecast with min/max

```python
from pyopenmeteo.api.seasonal import SeasonalAPI
from pyopenmeteo.params.seasonal_vars import DailySeasonalVars, SeasonalModels

api = SeasonalAPI()
resp = api.get(
    (43.65, -79.38),
    daily=[
        DailySeasonalVars.TEMPERATURE_2M_MEAN,
        DailySeasonalVars.TEMPERATURE_2M_MAX,
        DailySeasonalVars.TEMPERATURE_2M_MIN,
        DailySeasonalVars.PRECIPITATION_SUM,
    ],
    models=SeasonalModels.ECMWF_SEAS5_ENSEMBLE_MEAN,
    timezone="America/Toronto",
)

resp.to_csv("toronto_seasonal_daily.csv", section="daily")
```
