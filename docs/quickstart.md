# Quickstart

All examples use Toronto (latitude 43.65, longitude -79.38) as the example location.

## 1. Fetch hourly temperature for a location by name

Pass a place-name string instead of coordinates; meteopy resolves it automatically via the Geocoding API.

```python
from pyopenmeteo.api.forecast import ForecastAPI
from pyopenmeteo.params.forecast_vars import HourlyForecastVar

api = ForecastAPI()
resp = api.get(
    "Toronto",
    hourly=[HourlyForecastVar.TEMPERATURE_2M],
    timezone="America/Toronto",
)

for time, temp in zip(resp.hourly["time"], resp.hourly["temperature_2m"]):
    print(time, temp, resp.hourly_units["temperature_2m"])
```

## 2. Fetch daily max temperature with a date range

Use `start_date` and `end_date` to retrieve a specific historical or forecast window.

```python
from pyopenmeteo.api.forecast import ForecastAPI
from pyopenmeteo.params.forecast_vars import DailyForecastVar

api = ForecastAPI()
resp = api.get(
    (43.65, -79.38),
    daily=[DailyForecastVar.TEMPERATURE_2M_MAX, DailyForecastVar.TEMPERATURE_2M_MIN],
    start_date="2024-07-01",
    end_date="2024-07-07",
    timezone="America/Toronto",
)

for day, hi, lo in zip(
    resp.daily["time"],
    resp.daily["temperature_2m_max"],
    resp.daily["temperature_2m_min"],
):
    print(f"{day}  high={hi}°C  low={lo}°C")
```

## 3. Use pressure-level variables

The `pressure_level()` helper builds the correctly formatted variable string for upper-air data.

```python
from pyopenmeteo.api.forecast import ForecastAPI
from pyopenmeteo.params.pressure_levels import PressureVar, pressure_level, pressure_levels_range

api = ForecastAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[
        pressure_level(PressureVar.TEMPERATURE, 850),   # "temperature_850hPa"
        pressure_level(PressureVar.WIND_SPEED, 500),    # "wind_speed_500hPa"
        # or request a whole range at once:
        *pressure_levels_range(PressureVar.GEOPOTENTIAL_HEIGHT, 500, 1000),
    ],
    timezone="America/Toronto",
)

print(resp.hourly.keys())
```

## 4. Use a solar panel orientation for GTI

Supply a `PanelOrientation` to request Global Tilted Irradiance (GTI) for a fixed or tracked panel.

```python
from pyopenmeteo.api.forecast import ForecastAPI
from pyopenmeteo.params.forecast_vars import HourlyForecastVar
from pyopenmeteo.params.solar import PanelOrientation

api = ForecastAPI()

# Fixed panel: 35° tilt, south-facing (azimuth 0 = south)
panel = PanelOrientation(tilt=35, azimuth=0)

resp = api.get(
    (43.65, -79.38),
    hourly=[
        HourlyForecastVar.GLOBAL_TILTED_IRRADIANCE,
        HourlyForecastVar.SHORTWAVE_RADIATION,
    ],
    panel=panel,
    timezone="America/Toronto",
)

for time, gti in zip(resp.hourly["time"], resp.hourly["global_tilted_irradiance"]):
    print(time, gti, resp.hourly_units["global_tilted_irradiance"])
```

## 5. Export to pandas DataFrame and save to CSV

`WeatherResponse.to_pandas()` returns a `DatetimeIndex`-indexed DataFrame. `to_csv()` writes it directly to disk.

```python
from pyopenmeteo.api.forecast import ForecastAPI
from pyopenmeteo.params.forecast_vars import HourlyForecastVar, DailyForecastVar

api = ForecastAPI()
resp = api.get(
    (43.65, -79.38),
    hourly=[
        HourlyForecastVar.TEMPERATURE_2M,
        HourlyForecastVar.RELATIVE_HUMIDITY_2M,
        HourlyForecastVar.PRECIPITATION,
        HourlyForecastVar.WIND_SPEED_10M,
    ],
    timezone="America/Toronto",
    forecast_days=7,
)

# Convert to a pandas DataFrame
df = resp.to_pandas(section="hourly")
print(df.head())
print(df.dtypes)

# Save to CSV
resp.to_csv("toronto_forecast.csv", section="hourly")

# Or access it as a dict of numpy arrays
arrays = resp.to_numpy(section="hourly")
print(arrays["temperature_2m"][:24])  # first 24 hours
```
