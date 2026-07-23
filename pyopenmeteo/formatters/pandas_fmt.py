"""Pandas formatters for OpenMeteo WeatherResponse objects."""

_SECTIONS = ("hourly", "daily", "minutely_15", "current")


def to_dataframe(response, section="hourly"):
    """Convert a single WeatherResponse section to a pandas DataFrame.

    Args:
        response: A WeatherResponse instance.
        section: One of "hourly", "daily", "minutely_15", or "current".

    Returns:
        A pd.DataFrame indexed by DatetimeIndex on the "time" column.

    Raises:
        ImportError: If pandas is not installed (pip install pandas).
        ValueError: If the requested section contains no data.
    """
    try:
        import pandas as pd
    except ImportError:
        raise ImportError("pandas is required: pip install pandas")

    data = getattr(response, section, {})
    if not data:
        raise ValueError(f"No data in section '{section}'.")

    df = pd.DataFrame(data)
    if "time" in df.columns:
        df["time"] = pd.to_datetime(df["time"])
        df = df.set_index("time")
    return df


def to_dataframe_all(response):
    """Convert all available WeatherResponse sections to pandas DataFrames.

    Args:
        response: A WeatherResponse instance.

    Returns:
        A dict mapping section name to pd.DataFrame for each section that
        contains data. Keys are a subset of "hourly", "daily",
        "minutely_15", and "current".

    Raises:
        ImportError: If pandas is not installed (pip install pandas).
    """
    try:
        import pandas as pd  # noqa: F401 - validate import before iterating
    except ImportError:
        raise ImportError("pandas is required: pip install pandas")

    result = {}
    for section in _SECTIONS:
        data = getattr(response, section, {})
        if data:
            result[section] = to_dataframe(response, section)
    return result
