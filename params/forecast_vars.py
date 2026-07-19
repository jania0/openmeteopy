from enum import StrEnum

class HourlyForecastVar(StrEnum):
    # --- Temperature ---
    TEMPERATURE_2M              = "temperature_2m"
    TEMPERATURE_80M             = "temperature_80m"
    TEMPERATURE_120M            = "temperature_120m"
    TEMPERATURE_180M            = "temperature_180m"
    APPARENT_TEMPERATURE        = "apparent_temperature"
    DEW_POINT_2M                = "dew_point_2m"
    WET_BULB_TEMPERATURE_2M     = "wet_bulb_temperature_2m"

    # --- Humidity / Pressure ---
    RELATIVE_HUMIDITY_2M        = "relative_humidity_2m"
    PRESSURE_MSL                = "pressure_msl"
    SURFACE_PRESSURE            = "surface_pressure"
    VAPOUR_PRESSURE_DEFICIT     = "vapour_pressure_deficit"

    # --- Precipitation ---
    PRECIPITATION_PROBABILITY   = "precipitation_probability"
    PRECIPITATION               = "precipitation"
    RAIN                        = "rain"
    SHOWERS                     = "showers"
    SNOWFALL                    = "snowfall"
    SNOW_DEPTH                  = "snow_depth"

    # --- Wind ---
    WIND_SPEED_10M              = "wind_speed_10m"
    WIND_SPEED_80M              = "wind_speed_80m"
    WIND_SPEED_120M             = "wind_speed_120m"
    WIND_SPEED_180M             = "wind_speed_180m"
    WIND_DIRECTION_10M          = "wind_direction_10m"
    WIND_DIRECTION_80M          = "wind_direction_80m"
    WIND_DIRECTION_120M         = "wind_direction_120m"
    WIND_DIRECTION_180M         = "wind_direction_180m"
    WIND_GUSTS_10M              = "wind_gusts_10m"

    # --- Soil ---
    SOIL_TEMPERATURE_0CM        = "soil_temperature_0cm"
    SOIL_TEMPERATURE_6CM        = "soil_temperature_6cm"
    SOIL_TEMPERATURE_18CM       = "soil_temperature_18cm"
    SOIL_TEMPERATURE_54CM       = "soil_temperature_54cm"
    SOIL_MOISTURE_0_TO_1CM      = "soil_moisture_0_to_1cm"
    SOIL_MOISTURE_1_TO_3CM      = "soil_moisture_1_to_3cm"
    SOIL_MOISTURE_3_TO_9CM      = "soil_moisture_3_to_9cm"
    SOIL_MOSTURE_9_TO_27CM      = "soil_moisture_9_to_27cm"
    SOIL_MOISTURE_27_TO_81CM    = "soil_moisture_27_to_81cm"

    # --- Cloud Cover ---
    CLOUD_COVER                 = "cloud_cover"
    CLOUD_COVER_LOW             = "cloud_cover_low"
    CLOUD_COVER_MID             = "cloud_cover_mid"
    CLOUD_COVER_HIGH            = "cloud_cover_high"

    # --- UV --
    UV_INDEX                    = "uv_index"
    UV_INDEX_CLEAR_SKY          = "uv_index_clear_sky"

    # --- Atmospheric ---
    CAPE                        = "cape"
    LIFTED_INDEX                = "lifted_index"
    CONVECTIVE_INHIBITION       = "convective_inhibition"
    FREEZING_LEVEL_HEIGHT       = "freezing_level_height"
    BOUNDARY_LAYER_HEIGHT       = "boundary_layer_height"
    VISIBILITY                  = "visibility"
    EVAPOTRANSPIRATION          = "evapotranspiration"
    ET0_FAO_EVAPOTRANSPIRATION  = "etf_fa0_evapotranspiration"
    TOTAL_COLUMN_INTEGRATED_WATER_VAPOUR = "total_column_integrated_water_vapour"

    # -- Day/Night ---
    IS_DAY                      = "is_day"
    WEATHER_CODE                = "weather_code"
    SUNSHINE_DURATION           = "sunshine_duration"

    # --- Solar Radiation ---
    SHORTWAVE_RADIATION         = "shortwave_radiation"
    DIRECT_RADIATION            = "direct_radiation"
    DIFFUSE_RADIATION           = "diffuse_radiation"
    DIRECT_NORMAL_IRRADIANCE    = "direct_normal_irradiance"
    GLOBAL_TILTED_IRRADIANCE    = "global_tilted_irradiance"
    TERRESTRIAL_RADIATION       = "terrestrial_radiation"
    # Instant variants
    SHORTWAVE_RADIATION_INSTANT = "shortwave_radiation_instant"
    DIRECT_RADIATION_INSTANT    = "direct_radiation_instant"
    DIFFUSE_RADIATION_INSTANT   = "diffuse_radiation_instant"
    DIRECT_NORMAL_IRRADIANCE_INSTANT = "direct_normal_irradiance_instant"
    GLOBAL_TILTED_IRRADIANCE_INSTANT = "global_tilted_irradiance_instant"
    TERRESTRIAL_RADIATION_INSTANT= "terrestrial_radiation_instant"

class Minutely15ForecastVar(StrEnum):
    # --- Temperature ---
    TEMPERATURE_2M              = "temperature_2m"
    APPARENT_TEMPERATURE        = "apparent_temperature"
    DEW_POINT_2M                = "dew_point_2m"

    # --- Humidity / Pressure ---
    RELATIVE_HUMIDITY_2M        = "relative_humidity_2m"

    # --- Precipitation ---
    PRECIPITATION               = "precipitation"
    SNOWFALL                    = "snowfall"
    SNOWFALL_HEIGHT             = "snowfall_height"

    # --- Wind ---
    WIND_SPEED_10M              = "wind_speed_10m"
    WIND_SPEED_80M              = "wind_speed_80m"
    WIND_DIRECTION_10M          = "wind_direction_10m"
    WIND_DIRECTION_80M          = "wind_direction_80m"
    WIND_GUSTS                  = "wind_gusts_10m"

    # --- Atmospheric ---
    FREEZING_LEVEL_HEIGHT       = "freezing_level_height"
    SUNSHINE_DURATION           = "sunshine_duration"
    VISIBILITY                  = "visibility"
    CAPE                        = "cape"
    LIGHTNING_POTENTIAL         = "lightning_potential"

    # --- Day/Night ---
    WEATHER_CODE                = "weather_code"
    IS_DAY                      = "is_day"

    # --- Solar Radiation ---
    SHORTWAVE_RADIATION         = "shortwave_radiation"
    DIRECT_RADIATION            = "direct_radiation"
    DIFFUSE_RADIATION           = "diffuse_radiation"
    DIRECT_NORMAL_IRRADIANCE    = "direct_normal_irradiance"
    GLOBAL_TILTED_IRRADIANCE    = "global_tilted_irradiance"
    TERRESTRIAL_RADIATION       = "terrestrial_radiation"
    # Instant variants
    SHORTWAVE_RADIATION_INSTANT = "shortwave_radiation_instant"
    DIRECT_RADIATION_INSTANT    = "direct_radiation_instant"
    DIFFUSE_RADIATION_INSTANT   = "diffuse_radiation_instant"
    DIRECT_NORMAL_IRRADIANCE_INSTANT = "direct_normal_irradiance_instant"
    GLOBAL_TILTED_IRRADIANCE_INSTANT = "global_tilted_irradiance_instant"
    TERRESTRIAL_RADIATION_INSTANT= "terrestrial_radiation_instant"

class DailyForecastVar(StrEnum):
    WEATHER_CODE                = "weather_code"
    TEMPERATURE_2M_MAX          = "temperature_2m_max"
    TEMPERATURE_2M_MIN          = "temperature_2m_min"
    APPARENT_TEMPERATURE_MAX    = "apparent_temperature_max"
    APPARENT_TEMPERATURE_MIN    = "apparent_temperature_min"

    SUNRISE                     = "sunrise"
    SUNSET                      = "sunset"
    DAYLIGHT_DURATION           = "daylight_duration"
    SUNSHINE_DURATION           = "sunshine_duration"
    UV_INDEX_MAX                = "uv_index_max"
    UV_INDEX_CLEAR_SKY          = "uv_index_clear_sky"

    RAIN_SUM                    = "rain_sum"
    SHOWERS_SUM                 = "showers_sum"
    SNOWFALL_SUM                = "snowfall_sum"
    PRECIPITATION_SUM           = "precipitation_sum"
    PRECIPITATION_HOURS         = "precipitation_hours"
    PRECIPITATION_PROBABILITY_MAX = "precipitation_probability_max"

    WIND_SPEED_10M_MAX          = "wind_speed_10m_max"
    WIND_GUSTS_10M_MAX          = "wind_gusts_10m_max"
    WIND_DIRECTION_10M_DOMINANT = "wind_direction_10m_dominant"
    SHORTWAVE_RADIATION_SUM     = "shortwave_radiation_sum"
    ET0_FAO_EVAPOTRANSPIRATION  = "etf_fa0_evapotranspiration"

class CurrentForecastVar(StrEnum):
    """
    Current conditions variables. Per the docs, every hourly variable
    is also available as a current variable — these are just the ones
    explicitly listed on the current conditions section.
    """
    TEMPERATURE_2M           = "temperature_2m"
    RELATIVE_HUMIDITY_2M     = "relative_humidity_2m"
    APPARENT_TEMPERATURE     = "apparent_temperature"
    IS_DAY                   = "is_day"
    PRECIPITATION            = "precipitation"
    RAIN                     = "rain"
    SHOWERS                  = "showers"
    SNOWFALL                 = "snowfall"
    WEATHER_CODE             = "weather_code"
    CLOUD_COVER              = "cloud_cover"
    PRESSURE_MSL             = "pressure_msl"
    SURFACE_PRESSURE         = "surface_pressure"
    WIND_SPEED_10M           = "wind_speed_10m"
    WIND_DIRECTION_10M       = "wind_direction_10m"
    WIND_GUSTS_10M           = "wind_gusts_10m"

class ForecastModels(StrEnum):
    BEST_MATCH              = "best_match"
    EVMWF_IFS               = "ecmwf_ifs"
    EVMWF_IFS025            = "ecmwf_ifs025"
    ECMWF_AIFS025_SINGLE    = "ecmwf_aifs025_single"
    CMA_GRAPES_GLOBAL       = "cma_grapes_global"
    BOM_ACCESS_GLOBAL       = "bom_access_global"
    JMA_SEAMLESS            = "jma_seamless"
    JMA_MSM                 = "jma_msm"
    JMA_GSM                 = "jma_gsm"
    ICON_SEAMLESS           = "icon_seamless"
    ICON_GLOBAL             = "icon_global"
    ICON_EU                 = "icon_eu"
    ICON_D2                 = "icon_d2"
    METEOFRANCE_SEAMLESS    = "meteofrance_seamless"
    METEOFRANCE_ARPEGE_WORLD= "meteofrance_arpege_world"
    METEOFRANCE_ARPEGE_EUROPE = "meteofrance_arpege_europe"
    METEOFRANCE_AROME_FRANCE= "meteofrance_arome_france"
    METEOFRANCE_AROME_FRANCE_HD= "meteofrance_arome_france_hd"
    METNO_SEAMLESS          = "metno_seamless"
    METNO_NORDIC            = "metno_nordic"
    UKMO_SEAMLESS           = "ukmo_seamless"
    UKMO_GLOBAL_DETERMINISTIC_10KM = "ukmo_global_deterministic_10km"
    UKMO_UK_DETERMINISTIC_2KM= "ukmo_uk_deterministic_2km"
    GEOSPHERE_SEAMLESS      = "geosphere_seamless"
    GEOSPHERE_AROME_AUSTRIA = "geosphere_arome_austria"
    GFS_SEAMLESS            = "gfs_seamless"
    GFS_GLOBAL              = "gfs_globalmeteoswiss_icon_ch2"
    GFS_HRRR                = "gfs_hrrr"
    NCEP_NBM_CONUS          = "ncep_nbm_conus"
    NCEP_NAM_CONUS          = "ncep_nam_conus"
    GFS_GRAPHCAST025        = "gfs_graphcast025"
    NCEP_AIGFS025           = "ncep_aigfs025"
    NCEP_HGEFS025_ENSEMBLE_MEAN = "ncep_hgefs025_ensemble_mean"
    KMA_SEAMLESS            = "kma_seamless"
    KMA_LDPS                = "kma_ldps"
    KMA_GDPS                = "kma_gdps"
    GEM_SEAMLESS            = "gem_seamless"
    GEM_GLOBAL              = "gem_global"
    GEM_REGIONAL            = "gem_regional"
    GEM_HRDPS_CONTINENTAL   = "gem_hrdps_continental"
    GEM_HRDPS_WEST          = "gem_hrdps_west"
    ITALIA_METEO_ARPAE_ICON_2I = "italia_meteo_arpae_icon_2i"
    KNMI_SEAMLESS           = "knmi_seamless"
    KNMI_HARMONIE_AROME_EUROPE = "knmi_harmonie_arome_europe"
    KNMI_HARMONIE_AROME_NETHERLANDS = "knmi_harmonie_arome_netherlands"
    DMI_SEAMLESSDMI_SEAMLESS = "dmi_seamless"
    DMI_HARMONIE_AROME_EUROPE= "dmi_harmonie_arome_europe"
    METEOSWISS_ICON_SEAMLESS = "meteoswiss_icon_seamless"
    METEOSWISS_ICON_CH1     = "meteoswiss_icon_ch1"
    METEOSWISS_ICON_CH2     = "meteoswiss_icon_ch2"
