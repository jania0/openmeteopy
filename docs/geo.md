# Geocoding & Elevation APIs

## Geocoding API

**Endpoint URL:** `https://geocoding-api.open-meteo.com/v1/search`

**Class:** `api.geo.GeocodingAPI`

The GeocodingAPI provides fuzzy place-name search backed by the GeoNames database. It is used automatically by all weather API clients when you pass a string as `location`, but you can also call it directly to explore or disambiguate locations.

```python
from pyopenmeteo.api.geo import GeocodingAPI

api = GeocodingAPI()
```

### `GeocodingAPI.search()`

Search by place name and return the single top-ranked result.

| Parameter | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | required | Place name to search for. Minimum 2 characters. |
| `count` | `int` | `10` | Number of candidates to request from the API (1–100). |
| `language` | `str` | `"en"` | BCP-47 language code for localised names (e.g. `"fr"`, `"de"`, `"ja"`). |
| `country_code` | `str \| None` | `None` | ISO-3166-1 alpha-2 code to restrict results (e.g. `"CA"`, `"DE"`). |

**Returns:** `Location`

**Raises:**
- `LocationNotFoundError` if zero results are returned.
- `ValidationError` if `name` is fewer than 2 characters or `count` is outside [1, 100].

```python
loc = api.search("Toronto")
print(loc.latitude, loc.longitude)  # 43.7 -79.42

# Restrict to Canada
loc = api.search("Victoria", country_code="CA")
print(loc)  # Victoria, British Columbia, CA
```

### `GeocodingAPI.search_all()`

Search by place name and return **all** matching results. Useful when a name is ambiguous (e.g. "Springfield" in the US returns many cities).

| Parameter | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | required | Place name to search for. |
| `count` | `int` | `10` | Number of results to return (1–100). |
| `language` | `str` | `"en"` | BCP-47 language code. |
| `country_code` | `str \| None` | `None` | ISO-3166-1 alpha-2 country filter. |

**Returns:** `list[Location]` - possibly empty (does not raise `LocationNotFoundError`).

**Raises:** `ValidationError` for invalid `name` or `count`.

```python
results = api.search_all("Springfield", country_code="US", count=5)
for loc in results:
    print(loc)
```

### `GeocodingAPI.get_by_id()`

Resolve a location by its GeoNames numeric ID. Use this when you have stored an ID from a previous search and want to avoid repeating the fuzzy lookup.

| Parameter | Type | Description |
|---|---|---|
| `id` | `int` | GeoNames numeric identifier. |

**Returns:** `Location`

```python
loc = api.get_by_id(6167865)   # GeoNames ID for Toronto
print(loc.name, loc.latitude, loc.longitude)
```

## `Location` dataclass

`Location` objects are returned by all `GeocodingAPI` methods and are imported from `api.geo`.

```python
from pyopenmeteo.api.geo import Location
```

### Attributes

| Attribute | Type | Description |
|---|---|---|
| `name` | `str` | Localised location name (e.g. `"Toronto"`). |
| `latitude` | `float` | WGS84 latitude in decimal degrees. |
| `longitude` | `float` | WGS84 longitude in decimal degrees. |
| `elevation` | `float \| None` | Elevation above mean sea level in metres. |
| `timezone` | `str \| None` | tz database identifier, e.g. `"America/Toronto"`. |
| `country` | `str \| None` | Localised country name, e.g. `"Canada"`. |
| `country_code` | `str \| None` | ISO-3166-1 alpha-2 code, e.g. `"CA"`. |
| `admin1` | `str \| None` | First-level administrative area (state, province, region). |
| `population` | `int \| None` | Approximate number of inhabitants. |
| `id` | `int \| None` | Unique GeoNames numeric ID. |

`str(loc)` returns a human-readable label: `"name, admin1, country_code"`, e.g. `"Toronto, Ontario, CA"`.

---

## Elevation API

**Endpoint URL:** `https://api.open-meteo.com/v1/elevation`

**Class:** `api.geo.ElevationAPI`

The ElevationAPI returns terrain elevation from the **Copernicus DEM 2021** (GLO-90) dataset at approximately 90 m horizontal resolution. Supports scalar and batch lookups.

```python
from pyopenmeteo.api.geo import ElevationAPI

api = ElevationAPI()
```

### `ElevationAPI.get()`

Get terrain elevation for one or more coordinates.

| Parameter | Type | Description |
|---|---|---|
| `latitude` | `float \| list[float]` | Single latitude or list of up to 100 latitudes. |
| `longitude` | `float \| list[float]` | Single longitude or list of up to 100 longitudes. Must have the same length as `latitude`. |

**Returns:** `float` for scalar inputs; `list[float]` for list inputs.

**Raises:**
- `ValidationError` if `latitude` and `longitude` have different lengths.
- `APIError` on an HTTP error from the server.

```python
# Single point
elev = api.get(43.65, -79.38)
print(f"Toronto elevation: {elev} m")   # ~76.0 m

# Multiple points in one request
lats = [43.65, 48.85, 35.69]
lons = [-79.38,  2.35, 139.69]
elevs = api.get(lats, lons)
print(elevs)  # [76.0, 35.0, 37.0]
```

## Code examples

### Resolve a location and use coordinates in a weather call

```python
from pyopenmeteo.api.geo import GeocodingAPI
from pyopenmeteo.api.forecast import ForecastAPI
from pyopenmeteo.params.forecast_vars import HourlyForecastVar

geo = GeocodingAPI()
weather = ForecastAPI()

loc = geo.search("Banff", country_code="CA")
print(f"{loc.name}, {loc.admin1} - {loc.latitude:.4f}, {loc.longitude:.4f}")
print(f"Elevation: {loc.elevation} m   Timezone: {loc.timezone}")

resp = weather.get(
    (loc.latitude, loc.longitude),
    hourly=[HourlyForecastVar.TEMPERATURE_2M, HourlyForecastVar.WIND_SPEED_10M],
    timezone=loc.timezone,
)

df = resp.to_pandas("hourly")
print(df.head())
```

### Disambiguate multiple matching cities

```python
from pyopenmeteo.api.geo import GeocodingAPI

api = GeocodingAPI()
results = api.search_all("London", count=10)

for loc in results:
    print(f"{loc.name:20s} {loc.admin1 or '':25s} {loc.country_code}  pop={loc.population or 0:>10,}")
```

### Batch elevation lookup for a list of sites

```python
from pyopenmeteo.api.geo import ElevationAPI

api = ElevationAPI()

sites = {
    "Toronto": (43.65, -79.38),
    "Paris":   (48.85,   2.35),
    "Tokyo":   (35.69, 139.69),
    "Sydney":  (-33.87, 151.21),
}

lats = [c[0] for c in sites.values()]
lons = [c[1] for c in sites.values()]
elevs = api.get(lats, lons)

for (name, _), elev in zip(sites.items(), elevs):
    print(f"{name:10s}  {elev:6.1f} m")
```
