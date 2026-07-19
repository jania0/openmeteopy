from enum import StrEnum

class TemperatureUnit(StrEnum):
    CELSIUS    = "celsius"
    FAHRENHEIT = "fahrenheit"


class WindSpeedUnit(StrEnum):
    KMH    = "kmh"
    MS     = "ms"       # metres per second
    MPH    = "mph"
    KNOTS  = "kn"


class PrecipitationUnit(StrEnum):
    MM   = "mm"
    INCH = "inch"


class TimeFormat(StrEnum):
    ISO8601  = "iso8601"
    UNIXTIME = "unixtime"


class CellSelection(StrEnum):
    LAND    = "land"     # default — finds nearest land cell at similar elevation
    SEA     = "sea"      # prefers ocean grid cells
    NEAREST = "nearest"  # nearest cell regardless of land/sea


class LengthUnit(StrEnum):
    """Used by the Marine API for wave heights etc."""
    METRIC   = "metric"
    IMPERIAL = "imperial"
