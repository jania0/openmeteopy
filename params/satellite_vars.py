from enum import StrEnum

class HourlySatelliteVars(StrEnum):
    SHORTWAVE_RADIATION                 = "shortwave_radiation"
    DIRECT_RADIATION                    = "direct_radiation"
    DIFFUSE_RADIATION                   = "diffuse_radiation"
    DIRECT_NORMAL_IRRADIANCE            = "direct_normal_irradiance"
    SHORTWAVE_RADIATION_CLEAR_SKY       = "shortwave_radiation_clear_sky"
    GLOBAL_TILTED_IRRADIANCE            = "global_tilted_irradiance"
    TERRESTRIAL_RADIATION               = "terrestrial_radiation"
    SHORTWAVE_RADIATION_INSTANT         = "shortwave_radiation_instant"
    DIRECT_RADIATION_INSTANT            = "direct_radiation_instant"
    DIFFUSE_RADIATION_INSTANT           = "diffuse_radiation_instant"
    DIRECT_NORMAL_IRRADIANCE_INSTANT    = "direct_normal_irradiance_instant"
    SHORTWAVE_RADIATION_CLEAR_SKY_INSTANT= "shortwave_radiation_clear_sky_instant"
    GLOBAL_TILTED_IRRADIANCE_INSTANT    = "global_tilted_irradiance_instant"
    TERRESTRIAL_RADIATION_INSTANT       = "terrestrial_radiation_instant"
    IS_DAY                              = "is_day"
    SUNSHINE_DURATION                   = "sunshine_duration"

class SatelliteModels(StrEnum):
    SATELLITE_RADIATION_SEAMLESS        = "satellite_radiation_seamless"
    DWD_SIS_EUROPE_AFRICA_V4            = "dwd_sis_europe_africa_v4"
    EUMETSAT_LSA_SAF_MSG                = "eumetsat_lsa_saf_msg"
    EUMETSAT_LSA_SAF_IODC               = "eumetsat_lsa_saf_iodc"
    EUMETSAT_SARAH3                     = "eumetsat_sarah3"
    JMA_JAXA_HIMAWARI                   = "jma_jaxa_himawari"
    JMA_JAXA_MTG_FCI                    = "jma_jaxa_mtg_fci"

class DailySatelliteVars(StrEnum):
    SUNRISE                             = "sunrise"
    SUNSET                              = "sunset"
    DAYLIGHT_DURATION                   = "daylight_duration"
    SUNSHINE_DURATION                   = "sunshine_duration"
    SHORTWAVE_RADIATION_SUM             = "shortwave_radiation_sum"

