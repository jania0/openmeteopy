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

__all__ = [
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
]
