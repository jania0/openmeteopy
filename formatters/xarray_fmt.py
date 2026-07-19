"""xarray formatters for OpenMeteo WeatherResponse objects."""

_SECTIONS = ("hourly", "daily", "minutely_15", "current")


def to_dataset(response, section="hourly"):
    """Convert a single WeatherResponse section to an xarray Dataset.

    The "time" key is used as the coordinate dimension (dtype datetime64).
    All other keys become data variables. Dataset attributes are populated
    with the response location and timezone metadata.

    Args:
        response: A WeatherResponse instance.
        section: One of "hourly", "daily", "minutely_15", or "current".

    Returns:
        An xr.Dataset with a "time" coordinate and one variable per field.

    Raises:
        ImportError: If xarray is not installed (pip install xarray).
        ValueError: If the requested section contains no data.
    """
    try:
        import xarray as xr
    except ImportError:
        raise ImportError("xarray is required: pip install xarray")

    try:
        import numpy as np
    except ImportError:
        raise ImportError("numpy is required: pip install numpy")

    data = getattr(response, section, {})
    if not data:
        raise ValueError(f"No data in section '{section}'.")

    time = np.array(data["time"], dtype="datetime64[s]")
    data_vars = {
        key: ("time", values)
        for key, values in data.items()
        if key != "time"
    }

    dataset = xr.Dataset(data_vars, coords={"time": time})
    dataset.attrs["latitude"] = response.latitude
    dataset.attrs["longitude"] = response.longitude
    dataset.attrs["timezone"] = response.timezone
    return dataset


def to_dataset_all(response):
    """Merge all available WeatherResponse sections into one xarray Dataset.

    Variable names from different sections that collide are prefixed with
    their section name (e.g. "hourly_temperature_2m").

    Args:
        response: A WeatherResponse instance.

    Returns:
        An xr.Dataset containing variables from all sections that have data.

    Raises:
        ImportError: If xarray is not installed (pip install xarray).
        ImportError: If numpy is not installed (pip install numpy).
    """
    try:
        import xarray as xr
    except ImportError:
        raise ImportError("xarray is required: pip install xarray")

    try:
        import numpy as np
    except ImportError:
        raise ImportError("numpy is required: pip install numpy")

    # Collect per-section datasets and track which variable names appear more
    # than once so we can prefix them unambiguously.
    section_data = {}
    for section in _SECTIONS:
        data = getattr(response, section, {})
        if data:
            section_data[section] = data

    # Count how many sections each variable name (excluding "time") appears in.
    name_count: dict[str, int] = {}
    for data in section_data.values():
        for key in data:
            if key != "time":
                name_count[key] = name_count.get(key, 0) + 1

    merged_vars: dict = {}
    merged_coords: dict = {}

    for section, data in section_data.items():
        time = np.array(data["time"], dtype="datetime64[s]")
        coord_name = f"time_{section}" if "time" in merged_coords else "time"
        merged_coords[coord_name] = time

        for key, values in data.items():
            if key == "time":
                continue
            var_name = f"{section}_{key}" if name_count[key] > 1 else key
            merged_vars[var_name] = (coord_name, values)

    dataset = xr.Dataset(merged_vars, coords=merged_coords)
    dataset.attrs["latitude"] = response.latitude
    dataset.attrs["longitude"] = response.longitude
    dataset.attrs["timezone"] = response.timezone
    return dataset
