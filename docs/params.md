# Parameters Reference

This page documents all shared parameter types used across the meteopy API clients.

```python
from openmeteopy.params.units import (
    TemperatureUnit,
    WindSpeedUnit,
    PrecipitationUnit,
    TimeFormat,
    CellSelection,
    LengthUnit,
)
from openmeteopy.params.pressure_levels import (
    PressureVar,
    PRESSURE_LEVELS,
    PRESSURE_LEVEL_ALTITUDE,
    pressure_level,
    pressure_levels_range,
)
from openmeteopy.params.solar import PanelOrientation
```

---

## Units

### `TemperatureUnit`

| Member | API string | Description |
|---|---|---|
| `CELSIUS` | `"celsius"` | Degrees Celsius (default for all APIs). |
| `FAHRENHEIT` | `"fahrenheit"` | Degrees Fahrenheit. |

### `WindSpeedUnit`

| Member | API string | Description |
|---|---|---|
| `KMH` | `"kmh"` | Kilometres per hour (default). |
| `MS` | `"ms"` | Metres per second. |
| `MPH` | `"mph"` | Miles per hour. |
| `KNOTS` | `"kn"` | Knots. |

### `PrecipitationUnit`

| Member | API string | Description |
|---|---|---|
| `MM` | `"mm"` | Millimetres (default). |
| `INCH` | `"inch"` | Inches. |

### `TimeFormat`

| Member | API string | Description |
|---|---|---|
| `ISO8601` | `"iso8601"` | ISO 8601 date/datetime strings (default). |
| `UNIXTIME` | `"unixtime"` | Unix epoch seconds (integer). |

### `CellSelection`

Controls which grid cell is selected when the requested location falls near a land/sea boundary or a complex terrain.

| Member | API string | Description |
|---|---|---|
| `LAND` | `"land"` | Prefer the nearest land cell at similar elevation (default). |
| `SEA` | `"sea"` | Prefer ocean/sea grid cells. |
| `NEAREST` | `"nearest"` | Use the nearest grid cell regardless of land or sea type. |

### `LengthUnit`

Used by the **Marine API** for wave heights and other length measurements.

| Member | API string | Description |
|---|---|---|
| `METRIC` | `"metric"` | Metres (default). |
| `IMPERIAL` | `"imperial"` | Feet. |

---

## Pressure Levels

### `PressureVar`

The set of atmospheric variables available at pressure levels. Pass a `PressureVar` member (or its raw string equivalent) as the first argument to `pressure_level()` and `pressure_levels_range()`.

| Member | API string |
|---|---|
| `TEMPERATURE` | `"temperature"` |
| `RELATIVE_HUMIDITY` | `"relative_humidity"` |
| `DEW_POINT` | `"dew_point"` |
| `CLOUD_COVER` | `"cloud_cover"` |
| `WIND_SPEED` | `"wind_speed"` |
| `WIND_DIRECTION` | `"wind_direction"` |
| `GEOPOTENTIAL_HEIGHT` | `"geopotential_height"` |

### `PRESSURE_LEVELS`

All 19 valid pressure levels in hPa. Requesting a level not in this tuple raises `ValidationError`.

```python
from openmeteopy.params.pressure_levels import PRESSURE_LEVELS, PRESSURE_LEVEL_ALTITUDE
print(PRESSURE_LEVELS)
# (1000, 975, 950, 925, 900, 850, 800, 700, 600, 500, 400, 300, 250, 200, 150, 100, 70, 50, 30)
```

| hPa | Approx. altitude (m) |
|---|---|
| 1000 | 110 |
| 975 | 320 |
| 950 | 500 |
| 925 | 800 |
| 900 | 1000 |
| 850 | 1500 |
| 800 | 1900 |
| 700 | 3000 |
| 600 | 4200 |
| 500 | 5600 |
| 400 | 7200 |
| 300 | 9200 |
| 250 | 10400 |
| 200 | 11800 |
| 150 | 13500 |
| 100 | 15800 |
| 70 | 17700 |
| 50 | 19300 |
| 30 | 22000 |

`PRESSURE_LEVEL_ALTITUDE` is a `dict` mapping each hPa value to its approximate altitude in metres, available for reference.

### `pressure_level(variable, level) -> str`

Build a single pressure-level variable string.

```python
from openmeteopy.params.pressure_levels import PressureVar, pressure_level

pressure_level(PressureVar.TEMPERATURE, 850)      # "temperature_850hPa"
pressure_level(PressureVar.WIND_SPEED, 500)       # "wind_speed_500hPa"
pressure_level(PressureVar.GEOPOTENTIAL_HEIGHT, 300)  # "geopotential_height_300hPa"
pressure_level("relative_humidity", 700)          # "relative_humidity_700hPa"
```

Raises `ValidationError` if `level` is not in `PRESSURE_LEVELS`.

### `pressure_levels_range(variable, min_hpa, max_hpa) -> list[str]`

Build all valid pressure-level strings within the given inclusive range. Note: higher hPa = lower altitude.

```python
from openmeteopy.params.pressure_levels import PressureVar, pressure_levels_range

# All temperature levels from 850 hPa (1500 m) down to 1000 hPa (110 m)
levels = pressure_levels_range(PressureVar.TEMPERATURE, 850, 1000)
# ['temperature_850hPa', 'temperature_900hPa', 'temperature_925hPa',
#  'temperature_950hPa', 'temperature_975hPa', 'temperature_1000hPa']

# All humidity levels from 500 hPa through 300 hPa (mid troposphere)
rh_levels = pressure_levels_range(PressureVar.RELATIVE_HUMIDITY, 300, 500)
```

---

## Solar Panel Orientation

### `PanelOrientation`

Dataclass for specifying the physical orientation of a solar panel. Required when requesting GTI (Global Tilted Irradiance) variables from the Forecast or Satellite Radiation APIs.

```python
from openmeteopy.params.solar import PanelOrientation
```

#### Fields

| Field | Type | Valid range | Description |
|---|---|---|---|
| `tilt` | `float` | 0–90° or `nan` | Panel tilt from horizontal. `0` = flat/horizontal, `90` = perfectly vertical. Use `float("nan")` for a horizontal single-axis tracker (tilts on an up/down axis, always pointing toward the sun in elevation). |
| `azimuth` | `float` | -180–180° or `nan` | Compass bearing the panel faces. `0` = south, `-90` = east, `90` = west, `±180` = north. Use `float("nan")` for a vertical single-axis tracker (rotates east/west to track the sun in azimuth). |

If **both** `tilt` and `azimuth` are `nan`, a bi-axial tracker is assumed - the panel continuously faces the sun in both elevation and azimuth.

#### Tracker modes summary

| Configuration | `tilt` | `azimuth` |
|---|---|---|
| Fixed panel (south-facing, 35°) | `35` | `0` |
| Flat roof | `0` | `0` |
| East-facing vertical | `90` | `-90` |
| Horizontal single-axis tracker | `nan` | `0` (or any fixed azimuth) |
| Vertical single-axis tracker | any fixed tilt | `nan` |
| Bi-axial tracker | `nan` | `nan` |

#### `to_params() -> dict`

Returns `{"tilt": ..., "azimuth": ...}` - the flat dictionary that the API query builder merges into the HTTP request.

```python
panel = PanelOrientation(tilt=35, azimuth=0)
print(panel.to_params())  # {'tilt': 35, 'azimuth': 0}
```

#### Examples

```python
import math
from openmeteopy.params.solar import PanelOrientation

# Fixed south-facing panel at 35° for Toronto
fixed = PanelOrientation(tilt=35, azimuth=0)

# Flat roof (e.g. commercial building)
flat = PanelOrientation(tilt=0, azimuth=0)

# Horizontal single-axis tracker (common in utility-scale solar farms)
h_tracker = PanelOrientation(tilt=math.nan, azimuth=0)

# Bi-axial tracker (maximum possible yield)
biaxial = PanelOrientation(tilt=math.nan, azimuth=math.nan)

# Validation: these will raise ValidationError
# PanelOrientation(tilt=95, azimuth=0)    # tilt > 90
# PanelOrientation(tilt=35, azimuth=200)  # azimuth > 180
```

---

## Variable enum index

Each API has its own set of variable enums. Refer to the individual API documentation pages for the full lists:

| Enum | Module | Used by |
|---|---|---|
| `HourlyForecastVar` | `params.forecast_vars` | [Forecast API](forecast.md) |
| `DailyForecastVar` | `params.forecast_vars` | [Forecast API](forecast.md) |
| `CurrentForecastVar` | `params.forecast_vars` | [Forecast API](forecast.md) |
| `Minutely15ForecastVar` | `params.forecast_vars` | [Forecast API](forecast.md) |
| `ForecastModels` | `params.forecast_vars` | [Forecast API](forecast.md) |
| `HourlyArchiveVars` | `params.archive_vars` | [Historical API](historical.md) |
| `DailyArchiveVars` | `params.archive_vars` | [Historical API](historical.md) |
| `ArchiveModels` | `params.archive_vars` | [Historical API](historical.md) |
| `HourlyEnsembleVars` | `params.ensemble_vars` | [Ensemble API](ensemble.md) |
| `DailyEnsembleVars` | `params.ensemble_vars` | [Ensemble API](ensemble.md) |
| `EnsembleModels` | `params.ensemble_vars` | [Ensemble API](ensemble.md) |
| `DailyClimateVars` | `params.climate_vars` | [Climate API](climate.md) |
| `ClimateModels` | `params.climate_vars` | [Climate API](climate.md) |
| `HourlyMarineVars` | `params.marine_vars` | [Marine API](marine.md) |
| `DailyMarineVars` | `params.marine_vars` | [Marine API](marine.md) |
| `CurrentMarineVars` | `params.marine_vars` | [Marine API](marine.md) |
| `Minutely15MarineVars` | `params.marine_vars` | [Marine API](marine.md) |
| `MarineModels` | `params.marine_vars` | [Marine API](marine.md) |
| `HourlyAirQualityVars` | `params.airquality_vars` | [Air Quality API](air_quality.md) |
| `DailyFloodVars` | `params.flood_vars` | [Flood API](flood.md) |
| `FloodModels` | `params.flood_vars` | [Flood API](flood.md) |
| `HourlySeasonalVars` (`HourlyVars`) | `params.seasonal_vars` | [Seasonal API](seasonal.md) |
| `DailySeasonalVars` | `params.seasonal_vars` | [Seasonal API](seasonal.md) |
| `WeeklySeasonalVars` | `params.seasonal_vars` | [Seasonal API](seasonal.md) |
| `MonthlySeasonalVars` | `params.seasonal_vars` | [Seasonal API](seasonal.md) |
| `SeasonalModels` | `params.seasonal_vars` | [Seasonal API](seasonal.md) |
| `HourlySatelliteVars` | `params.satellite_vars` | [Satellite Radiation API](satellite.md) |
| `DailySatelliteVars` | `params.satellite_vars` | [Satellite Radiation API](satellite.md) |
| `SatelliteModels` | `params.satellite_vars` | [Satellite Radiation API](satellite.md) |
