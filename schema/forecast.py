class ForecastSchema:
    """
    Canonical Open-Meteo Forecast Schema
    This file defines everything the Forecast API supports.
    The API client only validates & consumes this data.

    Last updated: January 30, 2025
    """

    # === Timezones ===

    TIMEZONES = {
        "auto", "GMT",
        "America/Anchorage", "America/Los_Angeles", "America/Denver",
        "America/Chicago", "America/New_York", "America/Sao_Paulo",
        "Europe/London", "Europe/Berlin", "Europe/Moscow",
        "Africa/Cairo",
        "Asia/Bangkok", "Asia/Singapore", "Asia/Tokyo",
        "Australia/Sydney",
        "Pacific/Auckland",
    }

    # === Units ===

    TEMPERATURE_UNITS = {"celsius", "fahrenheit"}
    WIND_SPEED_UNITS = {"kmh", "ms", "mph", "kn"}
    PRECIPITATION_UNITS = {"mm", "inch"}
    TIMEFORMATS = {"iso8601", "unixtime"}

    # === Models ===

    MODELS = {
        "best_match",
        "ecmwf_ifs", "ecmwf_ifs025", "ecmwf_aifs025_single",
        "cma_grapes_global",
        "bom_access_global",
        "jma_seamless", "jma_msm", "jma_gsm",
        "icon_seamless", "icon_global", "icon_eu", "icon_d2",
        "meteofrance_seamless",
        "meteofrance_arpege_world", "meteofrance_arpege_europe",
        "meteofrance_arome_france", "meteofrance_arome_france_hd",
        "metno_seamless", "metno_nordic",
        "ukmo_seamless",
        "ukmo_global_deterministic_10km", "ukmo_uk_deterministic_2km",
        "gfs_seamless", "gfs_global", "gfs_hrrr", "gfs_graphcast025",
        "ncep_nbm_conus", "ncep_nam_conus",
        "kma_seamless", "kma_ldps", "kma_gdps",
        "gem_seamless", "gem_global", "gem_regional",
        "gem_hrdps_continental", "gem_hrdps_west",
        "italia_meteo_arpae_icon_2i",
        "knmi_seamless",
        "knmi_harmonie_arome_europe", "knmi_harmonie_arome_netherlands",
        "dmi_seamless", "dmi_harmonie_arome_europe",
        "meteoswiss_icon_seamless", "meteoswiss_icon_ch1", "meteoswiss_icon_ch2",
    }

    # === Range and Resolution Controls ===

    FORECAST_MINUTELY_15 = {4, 24, 48, 96}
    PAST_MINUTELY_15 = {4, 24, 48, 96}

    FORECAST_HOURS = {1, 6, 12, 24}
    PAST_HOURS = {1, 6, 12, 24}

    TEMPORAL_RESOLUTION = {"hourly_1", "hourly_3", "hourly_6", "native"}
    CELL_SELECTION = {"land", "sea", "nearest"}

    # === Solar Panel Geometry ===
    SOLAR_TILT_RANGE = (0, 90)         
    SOLAR_AZIMUTH_RANGE = (-180, 180)  

    # === Hourly Weather Variables ===

    HOURLY = {
        "temperature": {
            "temperature_2m", "apparent_temperature", "wet_bulb_temperature_2m",
            "dew_point_2m", "temperature_80m", "temperature_120m",
            "temperature_180m", "soil_temperature_0cm",
            "soil_temperature_6cm", "soil_temperature_18cm",
            "soil_temperature_54cm",
        },
        "humidity": {
            "relative_humidity_2m", "vapour_pressure_deficit",
            "total_column_integrated_water_vapour",
        },
        "precipitation": {
            "precipitation_probability", "precipitation",
            "rain", "showers", "snowfall", "snow_depth",
        },
        "wind": {
            "wind_speed_10m", "wind_speed_80m",
            "wind_speed_120m", "wind_speed_180m",
            "wind_direction_10m", "wind_direction_80m",
            "wind_direction_120m", "wind_direction_180m",
            "wind_gusts_10m",
        },
        "pressure": {
            "pressure_msl", "surface_pressure",
        },
        "clouds": {
            "cloud_cover", "cloud_cover_low",
            "cloud_cover_mid", "cloud_cover_high",
        },
        "weather_state": {
            "weather_code", "visibility", "is_day",
        },
        "atmospheric": {
            "cape", "lifted_index", "convective_inhibition",
            "freezing_level_height", "boundary_layer_height",
        },
        "evaporation": {
            "evapotranspiration", "et0_fao_evapotranspiration",
        },
        "soil_moisture": {
            "soil_moisture_0_to_1cm", "soil_moisture_1_to_3cm",
            "soil_moisture_3_to_9cm", "soil_moisture_9_to_27cm",
            "soil_moisture_27_to_81cm",
        },
        "solar": {
            "uv_index", "uv_index_clear_sky", "sunshine_duration",
        },
        "radiation": {
            "shortwave_radiation", "direct_radiation",
            "diffuse_radiation", "direct_normal_irradiance",
            "global_tilted_irradiance", "terrestrial_radiation",
            "shortwave_radiation_instant", "direct_radiation_instant",
            "diffuse_radiation_instant", "direct_normal_irradiance_instant",
            "global_tilted_irradiance_instant", "terrestrial_radiation_instant",
        },
    }

    # === 15 Minute Weather Variables ===

    MIN15 = {
        "temperature": {
            "temperature_2m", "apparent_temperature", "dew_point_2m",
        },
        "humidity": {
            "relative_humidity_2m",
        },
        "precipitation": {
            "precipitation", "rain", "snowfall", "snowfall_height",
        },
        "wind": {
            "wind_speed_10m", "wind_speed_80m",
            "wind_direction_10m", "wind_direction_80m",
            "wind_gusts_10m",
        },
        "storm": {
            "cape", "lightning_potential", "freezing_level_height",
        },
        "sun": {
            "sunshine_duration", "shortwave_radiation",
            "direct_radiation", "diffuse_radiation",
            "direct_normal_irradiance", "global_tilted_irradiance",
            "terrestrial_radiation",
        },
        "sun_instant": {
            "shortwave_radiation_instant", "direct_radiation_instant",
            "diffuse_radiation_instant", "direct_normal_irradiance_instant",
            "global_tilted_irradiance_instant", "terrestrial_radiation_instant",
        },
        "state": {
            "weather_code", "visibility", "is_day",
        },
    }

    # === Daily Weather Variables ===

    DAILY = {
        "temperature": {
            "temperature_2m_max", "temperature_2m_min",
            "apparent_temperature_max", "apparent_temperature_min",
        },
        "sun": {
            "sunrise", "sunset", "daylight_duration",
            "sunshine_duration", "uv_index_max", "uv_index_clear_sky_max",
        },
        "precipitation": {
            "rain_sum", "showers_sum", "snowfall_sum",
            "precipitation_sum", "precipitation_hours",
            "precipitation_probability_max",
        },
        "wind": {
            "wind_speed_10m_max", "wind_gusts_10m_max",
            "wind_direction_10m_dominant",
        },
        "radiation": {
            "shortwave_radiation_sum",
        },
        "evaporation": {
            "et0_fao_evapotranspiration",
        },
        "weather": {
            "weather_code",
        },
    }
