from enum import StrEnum

class DailyFloodVars(StrEnum):
    RIVER_DISCHARGE                 = "river_discharge"
    RIVER_DISCHARGE_MEAN            = "river_discharge_mean"
    RIVER_DISCHARGE_MEDIAN          = "river_discharge_median"
    RIVER_DISCHARGE_MIN             = "river_discharge_min"
    RIVER_DISCHARGE_MAX             = "river_discharge_max"
    RIVER_DISCHARGE_P25             = "river_discharge_p25"
    RIVER_DISCHARGE_P75             = "river_discharge_p75"

class FloodModels(StrEnum):
    SEAMLESS_V4                     = "seamless_v4"
    FORECAST_V4                     = "forecast_v4"
    CONSOLIDATED_V4                 = "consolidated_v4"
    SEAMLESS_V3                     = "seamless_v3"
    FORECAST_V3                     = "forecast_v3"
    CONSOLIDATED_V3                 = "consolidated_v3"

