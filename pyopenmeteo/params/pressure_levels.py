from enum import StrEnum
from pyopenmeteo.core.exceptions import ValidationError

# The 19 valid pressure levels, in order top-of-atmosphere to surface
PRESSURE_LEVELS = (
    1000, 975, 950, 925, 900, 850, 800,
    700, 600, 500, 400, 300, 250, 200,
    150, 100, 70, 50, 30,
)

# Approximate altitude in metres above sea level for each level
PRESSURE_LEVEL_ALTITUDE = {
    1000: 110,
    975:  320,
    950:  500,
    925:  800,
    900:  1000,
    850:  1500,
    800:  1900,
    700:  3000,
    600:  4200,
    500:  5600,
    400:  7200,
    300:  9200,
    250:  10400,
    200:  11800,
    150:  13500,
    100:  15800,
    70:   17700,
    50:   19300,
    30:   22000,
}

class PressureVar(StrEnum):
    """The variable types available at pressure levels."""
    TEMPERATURE          = "temperature"
    RELATIVE_HUMIDITY    = "relative_humidity"
    DEW_POINT            = "dew_point"
    CLOUD_COVER          = "cloud_cover"
    WIND_SPEED           = "wind_speed"
    WIND_DIRECTION       = "wind_direction"
    GEOPOTENTIAL_HEIGHT  = "geopotential_height"

def pressure_level(variable: PressureVar | str, level: int) -> str:
    """
    Build a pressure level variable string for the API.

    Args:
        variable: a PressureVar member, or a raw string like "temperature"
        level:    one of the 19 valid pressure levels in hPa

    Returns:
        e.g. "temperature_1000hPa", "wind_speed_500hPa"

    Raises:
        ValidationError if the level is not one of the 19 valid values.

    Example:
        pressure_level(PressureVar.TEMPERATURE, 850)
        # "temperature_850hPa"

        pressure_level(PressureVar.WIND_SPEED, 500)
        # "wind_speed_500hPa"
    """
    if level not in PRESSURE_LEVELS:
        raise ValidationError(
            f"Invalid pressure level {level}. "
            f"Must be one of: {sorted(PRESSURE_LEVELS, reverse=True)}"
        )
    return f"{variable}_{level}hPa"

def pressure_levels_range(
    variable: PressureVar | str,
    min_hpa: int,
    max_hpa: int,
) -> list[str]:
    """
    Build a list of pressure level strings across a range of levels.

    Note: higher hPa = lower altitude. So min_hpa=500, max_hpa=1000
    gives you 500 hPa through 1000 hPa (5.6 km down to 110 m).

    Args:
        variable: a PressureVar member
        min_hpa:  the lowest hPa value to include (highest altitude)
        max_hpa:  the highest hPa value to include (lowest altitude)

    Example:
        pressure_levels_range(PressureVar.TEMPERATURE, 500, 1000)
        # ["temperature_500hPa", "temperature_600hPa", ..., "temperature_1000hPa"]
    """
    return [
        pressure_level(variable, lvl)
        for lvl in PRESSURE_LEVELS
        if min_hpa <= lvl <= max_hpa
    ]


