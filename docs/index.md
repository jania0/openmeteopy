# meteopy — Python wrapper for OpenMeteo

## What is meteopy?

meteopy is a Python library that provides a clean, type-safe interface to every public endpoint of the [Open-Meteo](https://open-meteo.com/) weather API. It covers weather forecasts, historical reanalysis, ensemble probability runs, long-range climate projections, ocean wave data, air quality, river flooding, seasonal outlooks, satellite-observed solar radiation, geocoding, and terrain elevation — all through a consistent `get()` call that returns a `WeatherResponse` object you can immediately convert to pandas, numpy, or CSV.

## Quick example

```python
from api.forecast import ForecastAPI
from params.forecast_vars import HourlyForecastVar

api = ForecastAPI()
resp = api.get(
    (43.65, -79.38),          # Toronto
    hourly=[HourlyForecastVar.TEMPERATURE_2M],
    timezone="America/Toronto",
    forecast_days=7,
)

# Print the hourly temperatures
for t, v in zip(resp.hourly["time"], resp.hourly["temperature_2m"]):
    print(t, v, resp.hourly_units["temperature_2m"])
```

## Installation

```bash
pip install meteopy
```

> **Note:** `meteopy` is the fictional package name used for documentation purposes. Adjust as needed for your actual distribution name.

## Requirements

- Python 3.11 or later
- `requests` (HTTP transport)
- `pandas` / `numpy` / `xarray` — optional, required only when using the corresponding formatter methods (`to_pandas()`, `to_numpy()`)
- `openpyxl` — optional, required only for `to_excel()`

## Documentation pages

- [Quickstart](quickstart.md) — five short end-to-end examples
- [WeatherResponse](response.md) — all attributes and conversion methods
- [Exceptions](exceptions.md) — error classes and try/except patterns
- [Forecast API](forecast.md) — up to 16-day weather forecast
- [Historical Weather API](historical.md) — ERA5 reanalysis from 1940
- [Ensemble Forecast API](ensemble.md) — probabilistic forecasts from 15+ models
- [Climate Change Projections API](climate.md) — CMIP6 projections to 2050
- [Marine Forecast API](marine.md) — ocean wave and current forecasts
- [Air Quality API](air_quality.md) — CAMS pollutants, pollen, AQI
- [Flood API](flood.md) — GloFAS river discharge up to 210 days
- [Seasonal Forecast API](seasonal.md) — Copernicus C3S seasonal outlooks
- [Satellite Radiation API](satellite.md) — historical satellite solar radiation
- [Geocoding & Elevation APIs](geo.md) — place-name search and terrain elevation
- [Parameters Reference](params.md) — units, pressure levels, solar panel orientation
