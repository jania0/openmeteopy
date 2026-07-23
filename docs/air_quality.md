# Air Quality API

**Endpoint URL:** `https://air-quality-api.open-meteo.com/v1/air-quality`

**Class:** `api.air_quality.AirQualityAPI`

## Overview

The Air Quality API provides hourly air quality forecasts and current conditions for any location worldwide. Data comes from the **Copernicus Atmosphere Monitoring Service (CAMS)**, the EU's operational atmosphere monitoring system, covering pollutant concentrations, pollen counts, and standardised air quality indices (AQI).

Key characteristics:

- Up to **7 days** of forecast lead time
- Hourly and current-conditions resolutions
- European and global CAMS domains
- European AQI and United States AQI calculations included

```python
from pyopenmeteo.api.air_quality import AirQualityAPI

api = AirQualityAPI()
```

## `AirQualityAPI.get()`

| Parameter | Type | Default | Description |
|---|---|---|---|
| `location` | `tuple[float, float] \| list[float] \| str` | required | `(latitude, longitude)` or a place-name string. |
| `hourly` | `list[HourlyAirQualityVars \| str] \| None` | `None` | Hourly air quality variables. |
| `current` | `list[CurrentAirQualityVars \| str] \| None` | `None` | Current-conditions variables. Accepts the same variable set as `hourly`. |
| `timeformat` | `TimeFormat \| str \| None` | `iso8601` | `"iso8601"` or `"unixtime"`. |
| `timezone` | `str \| None` | `None` | tz database string or `"auto"`. |
| `past_days` | `int \| None` | `None` | Past days to include (0–92). |
| `forecast_days` | `int \| None` | `None` | Days ahead to forecast (1–5). |
| `past_hours` | `int \| None` | `None` | Past hours to include. |
| `forecast_hours` | `int \| None` | `None` | Hours ahead to forecast. |
| `start_date` | `str \| date \| None` | `None` | Explicit start date (`YYYY-MM-DD`). |
| `end_date` | `str \| date \| None` | `None` | Explicit end date. Required when `start_date` is set. |
| `domains` | `str \| None` | `None` | CAMS domain to use. See below. |

At least one of `hourly` or `current` must be supplied.

### `domains` parameter

| Value | Description |
|---|---|
| `"auto"` | Automatic selection based on location. |
| `"cams_europe"` | CAMS European regional model (~10 km over Europe). |
| `"cams_global_reanalysis"` | CAMS global reanalysis (historical). |
| `"cams_global_forecast"` | CAMS global forecast (~40 km). |

## `HourlyAirQualityVars`

### Particulates

| Member | API string | Description |
|---|---|---|
| `PM10` | `"pm10"` | Particulate matter ≤ 10 µm (µg/m³) |
| `PM2_5` | `"pm2_5"` | Particulate matter ≤ 2.5 µm (µg/m³) |
| `DUST` | `"dust"` | Dust aerosol concentration (µg/m³) |
| `PM10_WILDFIRES` | `"pm10_wildfires"` | PM10 from wildfire smoke (µg/m³) |
| `PM2_5_TOTAL_ORGANIC_MATTER` | `"pm2_5_total_organic_matter"` | PM2.5 organic matter fraction |
| `SEA_SALT_AEROSOL` | `"sea_salt_aerosol"` | Sea salt aerosol (µg/m³) |
| `SECONDARY_INORGANIC_AEROSOL` | `"secondary_inorganic_aerosol"` | Secondary inorganic aerosol |
| `RESIDENTIAL_ELEMENTARY_CARBON` | `"residential_elementary_carbon"` | BC from residential burning |
| `TOTAL_ELEMENTARY_CARBON` | `"total_elementary_carbon"` | Total black carbon |
| `AEROSOL_OPTICAL_DEPTH` | `"aerosol_optical_depth"` | Column-integrated aerosol optical depth |

### Gases

| Member | API string | Description |
|---|---|---|
| `CARBON_MONOXIDE` | `"carbon_monoxide"` | CO (µg/m³) |
| `CARBON_DIOXIDE` | `"carbon_dioxide"` | CO₂ (ppm) |
| `NITROGEN_DIOXIDE` | `"nitrogen_dioxide"` | NO₂ (µg/m³) |
| `NITROGEN_MONOXIDE` | `"nitrogen_monoxide"` | NO (µg/m³) |
| `SULPHUR_DIOXIDE` | `"sulphur_dioxide"` | SO₂ (µg/m³) |
| `OZONE` | `"ozone"` | O₃ (µg/m³) |
| `AMMONIA` | `"ammonia"` | NH₃ (µg/m³) |
| `METHANE` | `"methane"` | CH₄ (ppb) |
| `FORMALDEHYDE` | `"formaldehyde"` | HCHO (µg/m³) |
| `GLYOXAL` | `"glyoxal"` | CHOCHO (µg/m³) |
| `NON_METHANE_VOLATILE_ORGANIC_COMPOUNDS` | `"non_methane_volatile_organic_compounds"` | NMVOCs |
| `PEROXYACYL_NITRATES` | `"peroxyacyl_nitrates"` | PANs (µg/m³) |

### UV

| Member | API string |
|---|---|
| `UV_INDEX` | `"uv_index"` |
| `UV_INDEX_CLEAR_SKY` | `"uv_index_clear_sky"` |

### Pollen

| Member | API string | Notes |
|---|---|---|
| `ALDER_POLLEN` | `"alder_pollen"` | European domain only |
| `BIRCH_POLLEN` | `"birch_pollen"` | European domain only |
| `GRASS_POLLEN` | `"grass_pollen"` | European domain only |
| `MUGWORT_POLLEN` | `"mugwort_pollen"` | European domain only |
| `OLIVE_POLLEN` | `"olive_pollen"` | European domain only |
| `RAGWEED_POLLEN` | `"ragweed_pollen"` | European domain only |

### European AQI

`EUROPEAN_AQI`, `EUROPEAN_AQI_PM2_5`, `EUROPEAN_AQI_PM10`, `EUROPEAN_AQI_NITROGEN_DIOXIDE`, `EUROPEAN_AQI_OZONE`, `EUROPEAN_AQI_SULPHUR_DIOXIDE`

Values: 1 (Good) to 5 (Very Poor), following the European Environment Agency scale.

### US AQI

`US_AQI`, `US_AQI_PM2_5`, `US_AQI_PM10`, `US_AQI_NITROGEN_DIOXIDE`, `US_AQI_CARBON_MONOXIDE`, `US_AQI_OZONE`, `US_AQI_SULPHUR_DIOXIDE`

Values: 0–500, following the US EPA AQI scale.

## Code examples

### Hourly pollution forecast for Paris

```python
from pyopenmeteo.api.air_quality import AirQualityAPI
from pyopenmeteo.params.airquality_vars import HourlyAirQualityVars

api = AirQualityAPI()
resp = api.get(
    (48.85, 2.35),
    hourly=[
        HourlyAirQualityVars.PM2_5,
        HourlyAirQualityVars.PM10,
        HourlyAirQualityVars.NITROGEN_DIOXIDE,
        HourlyAirQualityVars.OZONE,
        HourlyAirQualityVars.EUROPEAN_AQI,
    ],
    forecast_days=3,
    timezone="Europe/Paris",
)

df = resp.to_pandas("hourly")
print(df[["pm2_5", "pm10", "nitrogen_dioxide", "european_aqi"]].head(24))
```

### Current air quality conditions

```python
from pyopenmeteo.api.air_quality import AirQualityAPI
from pyopenmeteo.params.airquality_vars import HourlyAirQualityVars

api = AirQualityAPI()
resp = api.get(
    "Toronto",
    current=[
        HourlyAirQualityVars.PM2_5,
        HourlyAirQualityVars.PM10,
        HourlyAirQualityVars.US_AQI,
        HourlyAirQualityVars.UV_INDEX,
    ],
    timezone="auto",
)

print(f"PM2.5:   {resp.current['pm2_5']} µg/m³")
print(f"PM10:    {resp.current['pm10']} µg/m³")
print(f"US AQI:  {resp.current['us_aqi']}")
print(f"UV Index: {resp.current['uv_index']}")
```

### Pollen forecast for allergy season

```python
from pyopenmeteo.api.air_quality import AirQualityAPI
from pyopenmeteo.params.airquality_vars import HourlyAirQualityVars

api = AirQualityAPI()
resp = api.get(
    (52.52, 13.41),  # Berlin
    hourly=[
        HourlyAirQualityVars.BIRCH_POLLEN,
        HourlyAirQualityVars.GRASS_POLLEN,
        HourlyAirQualityVars.RAGWEED_POLLEN,
    ],
    domains="cams_europe",
    forecast_days=5,
    timezone="Europe/Berlin",
)

df = resp.to_pandas("hourly")
print(df.head(48))
```

### Historical air quality with date range

```python
from pyopenmeteo.api.air_quality import AirQualityAPI
from pyopenmeteo.params.airquality_vars import HourlyAirQualityVars

api = AirQualityAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[
        HourlyAirQualityVars.PM2_5,
        HourlyAirQualityVars.OZONE,
        HourlyAirQualityVars.US_AQI,
    ],
    start_date="2023-06-01",
    end_date="2023-06-30",
    timezone="America/Toronto",
)

resp.to_csv("toronto_june2023_aq.csv", section="hourly")
```
