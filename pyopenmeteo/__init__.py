"""pyopenmeteo - a Python wrapper for the Open-Meteo weather API family."""

from pyopenmeteo.api.forecast import ForecastAPI
from pyopenmeteo.api.historical import HistoricalAPI, HistoricalForecastAPI
from pyopenmeteo.api.geo import GeocodingAPI, ElevationAPI, Location
from pyopenmeteo.api.marine import MarineAPI
from pyopenmeteo.api.climate import ClimateAPI
from pyopenmeteo.api.air_quality import AirQualityAPI
from pyopenmeteo.api.ensemble import EnsembleAPI
from pyopenmeteo.api.flood import FloodAPI
from pyopenmeteo.api.satellite import SatelliteRadiationAPI
from pyopenmeteo.api.seasonal import SeasonalAPI
from pyopenmeteo.core.exceptions import (
    MeteoPyError,
    APIError,
    RateLimitError,
    ServerError,
    GeocodingError,
    LocationNotFoundError,
    ValidationError,
    ConnectionError,
)
from pyopenmeteo.core.response import WeatherResponse
from pyopenmeteo.params.units import (
    TemperatureUnit,
    WindSpeedUnit,
    PrecipitationUnit,
    TimeFormat,
    CellSelection,
    LengthUnit,
)
from pyopenmeteo.params.pressure_levels import PressureVar, pressure_level, pressure_levels_range
from pyopenmeteo.params.solar import PanelOrientation

__version__ = "0.1.0"

__all__ = [
    # APIs
    "ForecastAPI",
    "HistoricalAPI",
    "HistoricalForecastAPI",
    "GeocodingAPI",
    "ElevationAPI",
    "Location",
    "MarineAPI",
    "ClimateAPI",
    "AirQualityAPI",
    "EnsembleAPI",
    "FloodAPI",
    "SatelliteRadiationAPI",
    "SeasonalAPI",
    # Exceptions
    "MeteoPyError",
    "APIError",
    "RateLimitError",
    "ServerError",
    "GeocodingError",
    "LocationNotFoundError",
    "ValidationError",
    "ConnectionError",
    # Response
    "WeatherResponse",
    # Units
    "TemperatureUnit",
    "WindSpeedUnit",
    "PrecipitationUnit",
    "TimeFormat",
    "CellSelection",
    "LengthUnit",
    # Pressure levels
    "PressureVar",
    "pressure_level",
    "pressure_levels_range",
    # Solar
    "PanelOrientation",
    # Version
    "__version__",
]
