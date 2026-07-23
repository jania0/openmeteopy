"""CSV formatters for OpenMeteo WeatherResponse objects."""

import io

from pyopenmeteo.formatters.pandas_fmt import to_dataframe


def to_csv(response, filepath: str, section: str = "hourly") -> None:
    """Write a WeatherResponse section to a CSV file.

    Args:
        response: A WeatherResponse instance.
        filepath: Destination path for the CSV file.
        section: One of "hourly", "daily", "minutely_15", or "current".

    Raises:
        ImportError: If pandas is not installed (pip install pandas).
        ValueError: If the requested section contains no data.
    """
    to_dataframe(response, section).to_csv(filepath)


def to_csv_string(response, section: str = "hourly") -> str:
    """Serialize a WeatherResponse section to a CSV-formatted string.

    Args:
        response: A WeatherResponse instance.
        section: One of "hourly", "daily", "minutely_15", or "current".

    Returns:
        The CSV content as a string.

    Raises:
        ImportError: If pandas is not installed (pip install pandas).
        ValueError: If the requested section contains no data.
    """
    buf = io.StringIO()
    to_dataframe(response, section).to_csv(buf)
    return buf.getvalue()
