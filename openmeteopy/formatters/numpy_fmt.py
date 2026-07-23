"""NumPy formatters for OpenMeteo WeatherResponse objects."""


def to_arrays(response, section="hourly"):
    """Convert a single WeatherResponse section to a dict of NumPy arrays.

    The "time" key is converted to dtype="datetime64[s]". All other keys
    are converted to dtype=float.

    Args:
        response: A WeatherResponse instance.
        section: One of "hourly", "daily", "minutely_15", or "current".

    Returns:
        A dict mapping variable name to np.ndarray.

    Raises:
        ImportError: If numpy is not installed (pip install numpy).
        ValueError: If the requested section contains no data.
    """
    try:
        import numpy as np
    except ImportError:
        raise ImportError("numpy is required: pip install numpy")

    data = getattr(response, section, {})
    if not data:
        raise ValueError(f"No data in section '{section}'.")

    result = {}
    for key, values in data.items():
        if key == "time":
            result[key] = np.array(values, dtype="datetime64[s]")
        else:
            result[key] = np.array(values, dtype=float)
    return result
