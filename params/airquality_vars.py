from enum import StrEnum

class HourlyAirQualityVars(StrEnum):
    PM10                    = "pm10"
    PM2_5                   = "pm2_5"
    CARBON_MONOXIDE         = "carbon_monoxide"
    CARBON_DIOXIDE          = "carbon_dioxide"
    NITROGEN_DIOXIDE        = "nitrogen_dioxide"
    SULPHUR_DIOXIDE         = "sulphur_dioxide"
    OZONE                   = "ozone"
    AEROSOL_OPTICAL_DEPTH   = "aerosol_optical_depth"
    DUST                    = "dust"
    UV_INDEX                = "uv_index"
    UV_INDEX_CLEAR_SKY      = "uv_index_clear_sky"
    AMMONIA                 = "ammonia"
    METHANE                 = "methane"
    ALDER_POLLEN            = "alder_pollen"
    BIRCH_POLLEN            = "birch_pollen"
    GRASS_POLLEN            = "grass_pollen"
    MUGWORT_POLLEN          = "mugwort_pollen"
    OLIVE_POLLEN            = "olive_pollen"
    RAGWEED_POLLEN          = "ragweed_pollen"

    FORMALDEHYDE            = "formaldehyde"
    GLYOXAL                 = "glyoxal"
    NON_METHANE_VOLATILE_ORGANIC_COMPOUNDS = "non_methane_volatile_organic_compounds"
    PM10_WILDFIRES          = "pm10_wildfires"
    PEROXYACYL_NITRATES     = "peroxyacyl_nitrates"
    SECONDARY_INORGANIC_AEROSOL = "secondary_inorganic_aerosol"
    RESIDENTIAL_ELEMENTARY_CARBON = "residential_elementary_carbon"
    TOTAL_ELEMENTARY_CARBON = "total_elementary_carbon"
    PM2_5_TOTAL_ORGANIC_MATTER = "pm2_5_total_organic_matter"
    SEA_SALT_AEROSOL        = "sea_salt_aerosol"
    NITROGEN_MONOXIDE       = "nitrogen_monoxide"

    # European Air Quality Index
    EUROPEAN_AQI            = "european_aqi"
    EUROPEAN_AQI_PM2_5      = "european_aqi_pm2_5"
    EUROPEAN_AQI_PM10       = "european_aqi_pm10"
    EUROPEAN_AQI_NITROGEN_DIOXIDE= "european_aqi_nitrogen_dioxide"
    EUROPEAN_AQI_OZONE      = "european_aqi_ozone"
    EUROPEAN_AQI_SULPHUR_DIOXIDE= "european_aqi_sulphur_dioxide"

    # US Air Quality Index
    US_AQI                  = "us_aqi"
    US_AQI_PM2_5            = "us_aqi_pm2_5"
    US_AQI_PM10             = "us_aqi_pm10"
    US_AQI_NITROGEN_DIOXIDE = "us_aqi_nitrogen_dioxide"
    US_AQI_CARBON_MONOXIDE  = "us_aqi_carbon_monoxide"
    US_AQI_OZONE            = "us_aqi_ozone"
    US_AQI_SULPHUR_DIOXIDE  = "us_aqi_sulphur_dioxide"

class CurrentAirQualityVars(StrEnum):
    # each in hourly is avail in current as well
    pass
