# Climate Change Projections API

**Endpoint URL:** `https://climate-api.open-meteo.com/v1/climate`

**Class:** `api.climate.ClimateAPI`

## Overview

The Climate Change Projections API provides **daily climate data from 1950 to 2050** based on CMIP6 high-resolution global climate models (GCMs). The models are downscaled to a **10 km** horizontal resolution, making them suitable for regional impact studies.

Some possible use cases include:

- Long-term climate trend analysis
- Climate change impact assessments
- Agricultural planning and adaptation studies
- Infrastructure design for future climate conditions

Unlike the weather forecast and historical APIs, this endpoint requires `daily` variables, `start_date`, and `end_date` to all be specified - there are no defaults.

```python
from pyopenmeteo.api.climate import ClimateAPI

api = ClimateAPI()
```

## `ClimateAPI.get()`

| Parameter | Type | Default | Description |
|---|---|---|---|
| `location` | `tuple[float, float] \| list[float] \| str` | required | `(latitude, longitude)` or a place-name string. |
| `daily` | `list[DailyClimateVars \| str]` | required | Daily variables to request. **Required.** |
| `start_date` | `str \| date` | required | Start of the date range (`YYYY-MM-DD`). **Required.** |
| `end_date` | `str \| date` | required | End of the date range (`YYYY-MM-DD`). **Required.** |
| `models` | `list[ClimateModels \| str] \| ClimateModels \| str \| None` | `None` | CMIP6 model(s) to use. If omitted, all models are returned. |
| `temperature_unit` | `TemperatureUnit \| str \| None` | `celsius` | `"celsius"` or `"fahrenheit"`. |
| `wind_speed_unit` | `WindSpeedUnit \| str \| None` | `kmh` | `"kmh"`, `"ms"`, `"mph"`, or `"kn"`. |
| `precipitation_unit` | `PrecipitationUnit \| str \| None` | `mm` | `"mm"` or `"inch"`. |
| `timeformat` | `TimeFormat \| str \| None` | `iso8601` | `"iso8601"` or `"unixtime"`. |
| `timezone` | `str \| None` | `None` | tz database string or `"auto"`. |
| `cell_selection` | `CellSelection \| str \| None` | `land` | `"land"`, `"sea"`, or `"nearest"`. |

`ValidationError` is raised if `daily`, `start_date`, or `end_date` is omitted.

## `ClimateModels`

Seven CMIP6 high-resolution models are available. When multiple models are requested, each variable is returned as a separate column per model in the response.

| Member | API string | Institution |
|---|---|---|
| `CMCC_CM2_VHR4` | `"CMCC_CM2_VHR4"` | CMCC (Italy) |
| `FGOALS_F3_H` | `"FGOALS_f3_H"` | LASG/IAP (China) |
| `HIRAM_SIT_HR` | `"HiRAM_SIT_HR"` | RCEC/Academia Sinica (Taiwan) |
| `MRI_AGCM3_2_S` | `"MRI_AGCM3_2_S"` | MRI (Japan) |
| `EC_EARTH3P_HR` | `"EC_Earth3P_HR"` | EC-Earth Consortium (Europe) |
| `MPI_ESM1_2_XR` | `"MPI_ESM1_2_XR"` | MPI-M (Germany) |
| `NICAM16_8S` | `"NICAM16_8S"` | NICAM Consortium (Japan) |

## `DailyClimateVars`

| Member | API string |
|---|---|
| `TEMPERATURE_2M_MEAN` | `"temperature_2m_mean"` |
| `TEMPERATURE_2M_MAX` | `"temperature_2m_max"` |
| `TEMPERATURE_2M_MIN` | `"temperature_2m_min"` |
| `WIND_SPEED_10M_MEAN` | `"wind_speed_10m_mean"` |
| `WIND_SPEED_10M_MAX` | `"wind_speed_10m_max"` |
| `CLOUD_COVER_MEAN` | `"cloud_cover_mean"` |
| `SHORTWAVE_RADIATION_SUM` | `"shortwave_radiation_sum"` |
| `RELATIVE_HUMIDITY_2M_MEAN` | `"relative_humidity_2m_mean"` |
| `RELATIVE_HUMIDITY_2M_MAX` | `"relative_humidity_2m_max"` |
| `RELATIVE_HUMIDITY_2M_MIN` | `"relative_humidity_2m_min"` |
| `DEW_POINT_2M_MEAN` | `"dew_point_2m_mean"` |
| `DEW_POINT_2M_MIN` | `"dew_point_2m_min"` |
| `DEW_POINT_2M_MAX` | `"dew_point_2m_max"` |
| `PRECIPITATION_SUM` | `"precipitation_sum"` |
| `RAIN_SUM` | `"rain_sum"` |
| `SNOWFALL_SUM` | `"snowfall_sum"` |
| `PRESSURE_MSL_MEAN` | `"pressure_msl_mean"` |
| `SOIL_MOISTURE_0_TO_10CM_MEAN` | `"soil_moisture_0_to_10cm_mean"` |
| `ET0_FAO_EVAPOTRANSPIRATION_SUM` | `"et0_fao_evapotranspiration_sum"` |

## Code examples

### Temperature trend for 2040–2050

```python
from pyopenmeteo.api.climate import ClimateAPI
from pyopenmeteo.params.climate_vars import DailyClimateVars, ClimateModels

api = ClimateAPI()
resp = api.get(
    (43.65, -79.38),
    daily=[
        DailyClimateVars.TEMPERATURE_2M_MAX,
        DailyClimateVars.TEMPERATURE_2M_MIN,
        DailyClimateVars.PRECIPITATION_SUM,
    ],
    models=ClimateModels.MRI_AGCM3_2_S,
    start_date="2040-01-01",
    end_date="2050-12-31",
)

df = resp.to_pandas("daily")
annual_mean = df["temperature_2m_max"].resample("YE").mean()
print(annual_mean)
```

### Multi-model ensemble comparison

```python
from pyopenmeteo.api.climate import ClimateAPI
from pyopenmeteo.params.climate_vars import DailyClimateVars, ClimateModels

api = ClimateAPI()
resp = api.get(
    (43.65, -79.38),
    daily=[DailyClimateVars.TEMPERATURE_2M_MEAN],
    models=[
        ClimateModels.CMCC_CM2_VHR4,
        ClimateModels.MRI_AGCM3_2_S,
        ClimateModels.EC_EARTH3P_HR,
        ClimateModels.MPI_ESM1_2_XR,
    ],
    start_date="2045-06-01",
    end_date="2045-08-31",
)

df = resp.to_pandas("daily")
# Each model returns a separate column, e.g.:
# temperature_2m_mean_CMCC_CM2_VHR4, temperature_2m_mean_MRI_AGCM3_2_S, ...
print(df.head())
```

### Historical baseline vs. future projection

```python
from pyopenmeteo.api.climate import ClimateAPI
from pyopenmeteo.params.climate_vars import DailyClimateVars, ClimateModels

api = ClimateAPI()

# Historical baseline (1980–2000)
baseline = api.get(
    (43.65, -79.38),
    daily=[DailyClimateVars.TEMPERATURE_2M_MAX],
    models=ClimateModels.MRI_AGCM3_2_S,
    start_date="1980-01-01",
    end_date="2000-12-31",
)

# Future projection (2030–2050)
future = api.get(
    (43.65, -79.38),
    daily=[DailyClimateVars.TEMPERATURE_2M_MAX],
    models=ClimateModels.MRI_AGCM3_2_S,
    start_date="2030-01-01",
    end_date="2050-12-31",
)

base_df = baseline.to_pandas("daily")
future_df = future.to_pandas("daily")

import numpy as np
print(f"Baseline mean max temp: {np.nanmean(base_df['temperature_2m_max']):.2f} °C")
print(f"Future mean max temp:   {np.nanmean(future_df['temperature_2m_max']):.2f} °C")
```
