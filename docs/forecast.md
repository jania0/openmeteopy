# Forecast API

**Endpoint URL:** `https://api.open-meteo.com/v1/forecast`

**Class:** `api.forecast.ForecastAPI`

## Overview

The Forecast API provides weather data for any location on Earth with up to **16 days** of lead time. It supports four time resolutions simultaneously:

- **Hourly** - 1-hour interval atmospheric variables at surface and upper-air levels
- **15-minute** - high-frequency surface variables for detailed intraday analysis
- **Daily** - daily aggregates (max/min temperature, precipitation sums, etc.)
- **Current conditions** - a single snapshot of current weather

Models range from global NWP (ECMWF IFS, GFS, ICON) to high-resolution regional models (HRRR, AROME, HARMONIE, etc.).

```python
from pyopenmeteo.api.forecast import ForecastAPI

api = ForecastAPI()
# or with a commercial API key and custom timeout:
api = ForecastAPI(timeout=60, apikey="your-key")
```

## Parameters

### `ForecastAPI.get()`

| Parameter | Type | Default | Description |
|---|---|---|---|
| `location` | `tuple[float, float] \| list[float] \| str` | required | `(latitude, longitude)` or a place-name string resolved via Geocoding. |
| `hourly` | `list[HourlyForecastVar \| str] \| None` | `None` | Hourly variables. Accepts enum members, raw strings, or pressure-level strings from `pressure_level()`. |
| `daily` | `list[DailyForecastVar \| str] \| None` | `None` | Daily aggregate variables. |
| `minutely_15` | `list[Minutely15ForecastVar \| str] \| None` | `None` | 15-minute interval variables. |
| `current` | `list[CurrentForecastVar \| str] \| None` | `None` | Current-conditions variables. |
| `temperature_unit` | `TemperatureUnit \| str \| None` | `celsius` | `"celsius"` or `"fahrenheit"`. |
| `wind_speed_unit` | `WindSpeedUnit \| str \| None` | `kmh` | `"kmh"`, `"ms"`, `"mph"`, or `"kn"`. |
| `precipitation_unit` | `PrecipitationUnit \| str \| None` | `mm` | `"mm"` or `"inch"`. |
| `timeformat` | `TimeFormat \| str \| None` | `iso8601` | `"iso8601"` or `"unixtime"`. |
| `timezone` | `str \| None` | `None` | tz database string (e.g. `"America/Toronto"`) or `"auto"`. |
| `past_days` | `int \| None` | `None` | Include this many past days (0–92). |
| `forecast_days` | `int \| None` | `7` | Days ahead to forecast (1–16). |
| `past_hours` | `int \| None` | `None` | Past hours to include (alternative to `past_days`). |
| `forecast_hours` | `int \| None` | `None` | Hours ahead to forecast (alternative to `forecast_days`). |
| `past_minutely_15` | `int \| None` | `None` | Past 15-minute intervals to include. |
| `forecast_minutely_15` | `int \| None` | `None` | Number of 15-minute forecast intervals. |
| `start_date` | `str \| date \| None` | `None` | Explicit start date (`YYYY-MM-DD`). |
| `end_date` | `str \| date \| None` | `None` | Explicit end date. Required when `start_date` is set. |
| `start_hour` | `str \| None` | `None` | Explicit start hour (ISO 8601 datetime). |
| `end_hour` | `str \| None` | `None` | Explicit end hour. |
| `models` | `list[ForecastModels \| str] \| ForecastModels \| str \| None` | `None` | Weather model(s) to use. Defaults to `best_match`. |
| `cell_selection` | `CellSelection \| str \| None` | `land` | `"land"`, `"sea"`, or `"nearest"`. |
| `panel` | `PanelOrientation \| None` | `None` | Solar panel orientation for GTI. Required when requesting `global_tilted_irradiance` variables. |

At least one of `hourly`, `daily`, `minutely_15`, or `current` must be supplied, or `ValidationError` is raised.

## Pressure-level variables

Upper-air data is requested by including specially formatted variable strings in the `hourly` list. Use the `pressure_level()` helper to build them correctly.

```python
from pyopenmeteo.params.pressure_levels import PressureVar, pressure_level, pressure_levels_range
```

### `pressure_level(variable, level) -> str`

Builds a single pressure-level variable string.

```python
pressure_level(PressureVar.TEMPERATURE, 850)     # "temperature_850hPa"
pressure_level(PressureVar.WIND_SPEED, 500)      # "wind_speed_500hPa"
pressure_level("relative_humidity", 925)         # "relative_humidity_925hPa"
```

Raises `ValidationError` if `level` is not one of the 19 valid levels.

### `pressure_levels_range(variable, min_hpa, max_hpa) -> list[str]`

Builds all levels within the given range (inclusive). Note: higher hPa = lower altitude.

```python
# All temperature levels from 500 hPa (~5.6 km) down to 1000 hPa (~110 m)
levels = pressure_levels_range(PressureVar.TEMPERATURE, 500, 1000)
```

### Valid pressure levels (`PRESSURE_LEVELS`)

All 19 levels in hPa, from near-surface to upper stratosphere:

| hPa | Approx. altitude |
|---|---|
| 1000 | 110 m |
| 975 | 320 m |
| 950 | 500 m |
| 925 | 800 m |
| 900 | 1000 m |
| 850 | 1500 m |
| 800 | 1900 m |
| 700 | 3000 m |
| 600 | 4200 m |
| 500 | 5600 m |
| 400 | 7200 m |
| 300 | 9200 m |
| 250 | 10400 m |
| 200 | 11800 m |
| 150 | 13500 m |
| 100 | 15800 m |
| 70 | 17700 m |
| 50 | 19300 m |
| 30 | 22000 m |

### `PressureVar` values

| Member | API string |
|---|---|
| `TEMPERATURE` | `"temperature"` |
| `RELATIVE_HUMIDITY` | `"relative_humidity"` |
| `DEW_POINT` | `"dew_point"` |
| `CLOUD_COVER` | `"cloud_cover"` |
| `WIND_SPEED` | `"wind_speed"` |
| `WIND_DIRECTION` | `"wind_direction"` |
| `GEOPOTENTIAL_HEIGHT` | `"geopotential_height"` |

## Solar panel / GTI variables

Global Tilted Irradiance (GTI) is the solar irradiance received on a panel surface. To request GTI variables, pass a `PanelOrientation` object to the `panel` parameter.

```python
from pyopenmeteo.params.solar import PanelOrientation
```

### `PanelOrientation(tilt, azimuth)`

| Field | Type | Range | Description |
|---|---|---|---|
| `tilt` | `float` | 0–90° or `nan` | Tilt from horizontal. 0° = flat, 90° = vertical. `float("nan")` = horizontal single-axis tracker (rotates on a horizontal up/down axis). |
| `azimuth` | `float` | -180–180° or `nan` | Compass direction the panel faces. 0 = south, -90 = east, 90 = west, ±180 = north. `float("nan")` = vertical single-axis tracker (rotates east/west). |

If **both** `tilt` and `azimuth` are `nan`, a bi-axial tracking system is assumed.

**Common configurations:**

```python
PanelOrientation(tilt=35, azimuth=0)                               # Fixed, south-facing, 35° slope
PanelOrientation(tilt=0,  azimuth=0)                               # Flat roof
PanelOrientation(tilt=float("nan"), azimuth=0)                     # Horizontal single-axis tracker
PanelOrientation(tilt=float("nan"), azimuth=float("nan"))          # Bi-axial tracker
```

`PanelOrientation.to_params()` returns `{"tilt": ..., "azimuth": ...}` for direct use in query parameters.

## Variable enums

### `HourlyForecastVar`

Selected members (see `params/forecast_vars.py` for the full list):

| Group | Members |
|---|---|
| Temperature | `TEMPERATURE_2M`, `TEMPERATURE_80M`, `TEMPERATURE_120M`, `TEMPERATURE_180M`, `APPARENT_TEMPERATURE`, `DEW_POINT_2M`, `WET_BULB_TEMPERATURE_2M` |
| Humidity / Pressure | `RELATIVE_HUMIDITY_2M`, `PRESSURE_MSL`, `SURFACE_PRESSURE`, `VAPOUR_PRESSURE_DEFICIT` |
| Precipitation | `PRECIPITATION_PROBABILITY`, `PRECIPITATION`, `RAIN`, `SHOWERS`, `SNOWFALL`, `SNOW_DEPTH` |
| Wind | `WIND_SPEED_10M`–`180M`, `WIND_DIRECTION_10M`–`180M`, `WIND_GUSTS_10M` |
| Soil | `SOIL_TEMPERATURE_0CM`–`54CM`, `SOIL_MOISTURE_0_TO_1CM`–`27_TO_81CM` |
| Cloud | `CLOUD_COVER`, `CLOUD_COVER_LOW`, `CLOUD_COVER_MID`, `CLOUD_COVER_HIGH` |
| UV | `UV_INDEX`, `UV_INDEX_CLEAR_SKY` |
| Atmospheric | `CAPE`, `LIFTED_INDEX`, `CONVECTIVE_INHIBITION`, `FREEZING_LEVEL_HEIGHT`, `BOUNDARY_LAYER_HEIGHT`, `VISIBILITY`, `EVAPOTRANSPIRATION`, `ET0_FAO_EVAPOTRANSPIRATION`, `TOTAL_COLUMN_INTEGRATED_WATER_VAPOUR` |
| Day/Night | `IS_DAY`, `WEATHER_CODE`, `SUNSHINE_DURATION` |
| Solar radiation | `SHORTWAVE_RADIATION`, `DIRECT_RADIATION`, `DIFFUSE_RADIATION`, `DIRECT_NORMAL_IRRADIANCE`, `GLOBAL_TILTED_IRRADIANCE`, `TERRESTRIAL_RADIATION` (plus `_INSTANT` variants) |

### `DailyForecastVar`

`WEATHER_CODE`, `TEMPERATURE_2M_MAX`, `TEMPERATURE_2M_MIN`, `APPARENT_TEMPERATURE_MAX`, `APPARENT_TEMPERATURE_MIN`, `SUNRISE`, `SUNSET`, `DAYLIGHT_DURATION`, `SUNSHINE_DURATION`, `UV_INDEX_MAX`, `UV_INDEX_CLEAR_SKY`, `RAIN_SUM`, `SHOWERS_SUM`, `SNOWFALL_SUM`, `PRECIPITATION_SUM`, `PRECIPITATION_HOURS`, `PRECIPITATION_PROBABILITY_MAX`, `WIND_SPEED_10M_MAX`, `WIND_GUSTS_10M_MAX`, `WIND_DIRECTION_10M_DOMINANT`, `SHORTWAVE_RADIATION_SUM`, `ET0_FAO_EVAPOTRANSPIRATION`

### `CurrentForecastVar`

`TEMPERATURE_2M`, `RELATIVE_HUMIDITY_2M`, `APPARENT_TEMPERATURE`, `IS_DAY`, `PRECIPITATION`, `RAIN`, `SHOWERS`, `SNOWFALL`, `WEATHER_CODE`, `CLOUD_COVER`, `PRESSURE_MSL`, `SURFACE_PRESSURE`, `WIND_SPEED_10M`, `WIND_DIRECTION_10M`, `WIND_GUSTS_10M`

### `Minutely15ForecastVar`

Covers temperature, humidity, precipitation, wind, atmospheric, day/night and all solar radiation variables at 15-minute resolution. Key additions over the hourly set: `SNOWFALL_HEIGHT`, `LIGHTNING_POTENTIAL`.

### `ForecastModels`

Notable members: `BEST_MATCH`, `ECMWF_IFS`, `ECMWF_IFS025`, `ECMWF_AIFS025_SINGLE`, `GFS_SEAMLESS`, `GFS_HRRR`, `ICON_SEAMLESS`, `ICON_GLOBAL`, `ICON_EU`, `ICON_D2`, `METEOFRANCE_SEAMLESS`, `METEOFRANCE_AROME_FRANCE`, `METNO_SEAMLESS`, `UKMO_SEAMLESS`, `GEM_SEAMLESS`, `GEM_HRDPS_CONTINENTAL`, `KMA_SEAMLESS`, and more. See `params/forecast_vars.py` for the full enumeration.

## Code examples

### Basic 7-day hourly forecast

```python
from pyopenmeteo.api.forecast import ForecastAPI
from pyopenmeteo.params.forecast_vars import HourlyForecastVar, DailyForecastVar

api = ForecastAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[
        HourlyForecastVar.TEMPERATURE_2M,
        HourlyForecastVar.PRECIPITATION_PROBABILITY,
        HourlyForecastVar.WIND_SPEED_10M,
    ],
    daily=[
        DailyForecastVar.TEMPERATURE_2M_MAX,
        DailyForecastVar.PRECIPITATION_SUM,
    ],
    timezone="America/Toronto",
    forecast_days=7,
)

df = resp.to_pandas("hourly")
print(df.head())
```

### Current conditions

```python
from pyopenmeteo.api.forecast import ForecastAPI
from pyopenmeteo.params.forecast_vars import CurrentForecastVar

api = ForecastAPI()
resp = api.get(
    "Toronto",
    current=[
        CurrentForecastVar.TEMPERATURE_2M,
        CurrentForecastVar.APPARENT_TEMPERATURE,
        CurrentForecastVar.WEATHER_CODE,
        CurrentForecastVar.WIND_SPEED_10M,
    ],
    timezone="auto",
)

print(f"Time:        {resp.current['time']}")
print(f"Temperature: {resp.current['temperature_2m']} {resp.current_units['temperature_2m']}")
print(f"Feels like:  {resp.current['apparent_temperature']} {resp.current_units['apparent_temperature']}")
```

### Pressure-level sounding

```python
from pyopenmeteo.api.forecast import ForecastAPI
from pyopenmeteo.params.pressure_levels import PressureVar, pressure_levels_range

api = ForecastAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[
        *pressure_levels_range(PressureVar.TEMPERATURE, 500, 1000),
        *pressure_levels_range(PressureVar.RELATIVE_HUMIDITY, 500, 1000),
    ],
    timezone="America/Toronto",
    forecast_days=2,
)

df = resp.to_pandas("hourly")
print(df.filter(like="temperature").head())
```

### GTI for a rooftop solar installation

```python
from pyopenmeteo.api.forecast import ForecastAPI
from pyopenmeteo.params.forecast_vars import HourlyForecastVar
from pyopenmeteo.params.solar import PanelOrientation

api = ForecastAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[
        HourlyForecastVar.GLOBAL_TILTED_IRRADIANCE,
        HourlyForecastVar.GLOBAL_TILTED_IRRADIANCE_INSTANT,
        HourlyForecastVar.SHORTWAVE_RADIATION,
    ],
    panel=PanelOrientation(tilt=30, azimuth=0),
    timezone="America/Toronto",
)

df = resp.to_pandas("hourly")
daily_gti = df["global_tilted_irradiance"].resample("D").sum() / 1000  # kWh/m²
print(daily_gti)
```

### Selecting a specific weather model

```python
from pyopenmeteo.api.forecast import ForecastAPI
from pyopenmeteo.params.forecast_vars import HourlyForecastVar, ForecastModels

api = ForecastAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[HourlyForecastVar.TEMPERATURE_2M, HourlyForecastVar.PRECIPITATION],
    models=ForecastModels.GFS_HRRR,
    timezone="America/Toronto",
    forecast_days=2,
)
```
