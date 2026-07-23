"""openmeteopy - a Python wrapper for the Open-Meteo weather API family."""

from openmeteopy.api.forecast import ForecastAPI
from openmeteopy.api.historical import HistoricalAPI, HistoricalForecastAPI
from openmeteopy.api.geo import GeocodingAPI, ElevationAPI, Location
from openmeteopy.api.marine import MarineAPI
from openmeteopy.api.climate import ClimateAPI
from openmeteopy.api.air_quality import AirQualityAPI
from openmeteopy.api.ensemble import EnsembleAPI
from openmeteopy.api.flood import FloodAPI
from openmeteopy.api.satellite import SatelliteRadiationAPI
from openmeteopy.api.seasonal import SeasonalAPI
from openmeteopy.core.exceptions import (
    MeteoPyError,
    APIError,
    RateLimitError,
    ServerError,
    GeocodingError,
    LocationNotFoundError,
    ValidationError,
    ConnectionError,
)
from openmeteopy.core.response import WeatherResponse
from openmeteopy.params.units import (
    TemperatureUnit,
    WindSpeedUnit,
    PrecipitationUnit,
    TimeFormat,
    CellSelection,
    LengthUnit,
)
from openmeteopy.params.pressure_levels import PressureVar, pressure_level, pressure_levels_range
from openmeteopy.params.solar import PanelOrientation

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
