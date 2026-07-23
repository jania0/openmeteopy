# Satellite Radiation API

**Endpoint URL:** `https://satellite-radiation-api.open-meteo.com/v1/satellite-radiation`

**Class:** `api.satellite.SatelliteRadiationAPI`

## Overview

The Satellite Radiation API provides **satellite-observed solar radiation** measurements and derived products. Unlike NWP-modelled radiation, the data originates from direct satellite observations - primarily from geostationary satellites such as:

- **MSG SEVIRI** (Meteosat Second Generation) - Europe, Africa, Middle East
- **Himawari** (JMA/JAXA) - Asia, Pacific
- **MTG FCI** (Meteosat Third Generation, Flexible Combined Imager) - newer operational series
- **SARAH-3** (EUMETSAT CM SAF) - Europe and Africa, 1983–present

These datasets provide historical archives of actual measured irradiance, making them ideal for:

- Solar energy resource assessments
- Long-term solar irradiance climatologies
- Validation of NWP radiation forecasts
- Photovoltaic performance modelling with GTI

```python
from openmeteopy.api.satellite import SatelliteRadiationAPI

api = SatelliteRadiationAPI()
```

> **Note:** `api/satellite.py` is not yet in the repository. The variable enums and models are defined in `params/satellite_vars.py`. The documentation below reflects the intended interface.

## `SatelliteRadiationAPI.get()` - expected parameters

| Parameter | Type | Description |
|---|---|---|
| `location` | `tuple[float, float] \| list[float] \| str` | `(latitude, longitude)` or a place-name string. |
| `hourly` | `list[HourlySatelliteVars \| str] \| None` | Hourly satellite radiation variables. |
| `daily` | `list[DailySatelliteVars \| str] \| None` | Daily satellite radiation aggregates. |
| `models` | `list[SatelliteModels \| str] \| SatelliteModels \| str \| None` | Satellite model/source dataset. |
| `start_date` | `str \| date \| None` | Start date (`YYYY-MM-DD`). |
| `end_date` | `str \| date \| None` | End date (`YYYY-MM-DD`). |
| `timezone` | `str \| None` | tz database string or `"auto"`. |
| `timeformat` | `TimeFormat \| str \| None` | `"iso8601"` or `"unixtime"`. |
| `panel` | `PanelOrientation \| None` | Solar panel orientation for GTI. Required when requesting `global_tilted_irradiance` variables. |

## `SatelliteModels`

| Member | API string | Coverage / Description |
|---|---|---|
| `SATELLITE_RADIATION_SEAMLESS` | `"satellite_radiation_seamless"` | Automatic best-fit blend of all available satellite sources. |
| `DWD_SIS_EUROPE_AFRICA_V4` | `"dwd_sis_europe_africa_v4"` | DWD Surface Incoming Shortwave - Europe and Africa. |
| `EUMETSAT_LSA_SAF_MSG` | `"eumetsat_lsa_saf_msg"` | EUMETSAT LSA-SAF from MSG SEVIRI - Europe, Africa, Middle East. |
| `EUMETSAT_LSA_SAF_IODC` | `"eumetsat_lsa_saf_iodc"` | EUMETSAT LSA-SAF Indian Ocean Data Coverage - Indian Ocean, parts of Asia. |
| `EUMETSAT_SARAH3` | `"eumetsat_sarah3"` | EUMETSAT CM SAF SARAH-3 - Europe and Africa, 1983–present. |
| `JMA_JAXA_HIMAWARI` | `"jma_jaxa_himawari"` | JMA/JAXA Himawari - Asia and Pacific. |
| `JMA_JAXA_MTG_FCI` | `"jma_jaxa_mtg_fci"` | JMA/JAXA Meteosat Third Generation FCI - next-generation European series. |

## `HourlySatelliteVars`

| Member | API string | Description |
|---|---|---|
| `SHORTWAVE_RADIATION` | `"shortwave_radiation"` | Global horizontal irradiance (W/m²) - integrated over hour |
| `DIRECT_RADIATION` | `"direct_radiation"` | Direct horizontal irradiance (W/m²) |
| `DIFFUSE_RADIATION` | `"diffuse_radiation"` | Diffuse horizontal irradiance (W/m²) |
| `DIRECT_NORMAL_IRRADIANCE` | `"direct_normal_irradiance"` | DNI (W/m²) |
| `SHORTWAVE_RADIATION_CLEAR_SKY` | `"shortwave_radiation_clear_sky"` | Clear-sky GHI (W/m²) |
| `GLOBAL_TILTED_IRRADIANCE` | `"global_tilted_irradiance"` | GTI on panel surface (W/m²) - requires `panel` |
| `TERRESTRIAL_RADIATION` | `"terrestrial_radiation"` | Extraterrestrial radiation (W/m²) |
| `SHORTWAVE_RADIATION_INSTANT` | `"shortwave_radiation_instant"` | Instantaneous GHI (W/m²) |
| `DIRECT_RADIATION_INSTANT` | `"direct_radiation_instant"` | Instantaneous direct horizontal (W/m²) |
| `DIFFUSE_RADIATION_INSTANT` | `"diffuse_radiation_instant"` | Instantaneous diffuse horizontal (W/m²) |
| `DIRECT_NORMAL_IRRADIANCE_INSTANT` | `"direct_normal_irradiance_instant"` | Instantaneous DNI (W/m²) |
| `SHORTWAVE_RADIATION_CLEAR_SKY_INSTANT` | `"shortwave_radiation_clear_sky_instant"` | Instantaneous clear-sky GHI (W/m²) |
| `GLOBAL_TILTED_IRRADIANCE_INSTANT` | `"global_tilted_irradiance_instant"` | Instantaneous GTI (W/m²) |
| `TERRESTRIAL_RADIATION_INSTANT` | `"terrestrial_radiation_instant"` | Instantaneous extraterrestrial (W/m²) |
| `IS_DAY` | `"is_day"` | 1 during daylight hours, 0 at night |
| `SUNSHINE_DURATION` | `"sunshine_duration"` | Sunshine duration in seconds per hour |

## `DailySatelliteVars`

| Member | API string | Description |
|---|---|---|
| `SUNRISE` | `"sunrise"` | Sunrise time (ISO 8601 or Unix) |
| `SUNSET` | `"sunset"` | Sunset time |
| `DAYLIGHT_DURATION` | `"daylight_duration"` | Daylight duration in seconds |
| `SUNSHINE_DURATION` | `"sunshine_duration"` | Total sunshine duration in seconds |
| `SHORTWAVE_RADIATION_SUM` | `"shortwave_radiation_sum"` | Daily GHI sum (MJ/m²) |

## GTI with `PanelOrientation`

Requesting `GLOBAL_TILTED_IRRADIANCE` or `GLOBAL_TILTED_IRRADIANCE_INSTANT` requires a `PanelOrientation` object, the same as in the Forecast API.

```python
from openmeteopy.params.solar import PanelOrientation

panel = PanelOrientation(tilt=35, azimuth=0)  # south-facing, 35° tilt
```

See [Parameters Reference - Solar](params.md#solar-panel-orientation) for all orientation modes including tracker configurations.

## Code examples

### Historical solar resource assessment

```python
from openmeteopy.api.satellite import SatelliteRadiationAPI
from openmeteopy.params.satellite_vars import HourlySatelliteVars, DailySatelliteVars, SatelliteModels

api = SatelliteRadiationAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[
        HourlySatelliteVars.SHORTWAVE_RADIATION,
        HourlySatelliteVars.DIRECT_NORMAL_IRRADIANCE,
        HourlySatelliteVars.DIFFUSE_RADIATION,
    ],
    daily=[DailySatelliteVars.SHORTWAVE_RADIATION_SUM],
    models=SatelliteModels.SATELLITE_RADIATION_SEAMLESS,
    start_date="2022-01-01",
    end_date="2022-12-31",
    timezone="America/Toronto",
)

df_hourly = resp.to_pandas("hourly")
df_daily  = resp.to_pandas("daily")

# Annual GHI sum
import numpy as np
annual_ghi = np.nansum(df_daily["shortwave_radiation_sum"])
print(f"Annual GHI: {annual_ghi:.0f} MJ/m² ({annual_ghi / 3.6:.0f} kWh/m²)")
```

### GTI for tilted solar panels

```python
from openmeteopy.api.satellite import SatelliteRadiationAPI
from openmeteopy.params.satellite_vars import HourlySatelliteVars, SatelliteModels
from openmeteopy.params.solar import PanelOrientation

api = SatelliteRadiationAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[
        HourlySatelliteVars.GLOBAL_TILTED_IRRADIANCE,
        HourlySatelliteVars.SHORTWAVE_RADIATION,
    ],
    panel=PanelOrientation(tilt=35, azimuth=0),
    models=SatelliteModels.EUMETSAT_SARAH3,
    start_date="2020-06-01",
    end_date="2020-06-30",
    timezone="America/Toronto",
)

df = resp.to_pandas("hourly")
# Daily GTI sum in kWh/m²
daily_gti = df["global_tilted_irradiance"].resample("D").sum() / 1000
print(daily_gti)
```

### Compare clear-sky vs. actual irradiance

```python
from openmeteopy.api.satellite import SatelliteRadiationAPI
from openmeteopy.params.satellite_vars import HourlySatelliteVars

api = SatelliteRadiationAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[
        HourlySatelliteVars.SHORTWAVE_RADIATION,
        HourlySatelliteVars.SHORTWAVE_RADIATION_CLEAR_SKY,
        HourlySatelliteVars.SUNSHINE_DURATION,
    ],
    start_date="2023-07-01",
    end_date="2023-07-31",
    timezone="America/Toronto",
)

df = resp.to_pandas("hourly")
df["cloud_reduction_fraction"] = 1 - df["shortwave_radiation"] / df["shortwave_radiation_clear_sky"].clip(lower=1)
print(df[["shortwave_radiation", "shortwave_radiation_clear_sky", "cloud_reduction_fraction"]].head(24))
```
