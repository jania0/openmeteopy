"""Tests for core.response.WeatherResponse."""

import sys
import os
from unittest.mock import patch, MagicMock

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from openmeteopy.core.response import WeatherResponse


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _make_hourly_raw():
    return {
        "latitude": 43.65,
        "longitude": -79.38,
        "hourly": {
            "time": ["2024-01-01T00:00", "2024-01-01T01:00", "2024-01-01T02:00"],
            "temperature_2m": [-5.1, -5.4, -5.8],
        },
    }


def _make_daily_raw():
    return {
        "latitude": 43.65,
        "longitude": -79.38,
        "daily": {
            "time": ["2024-01-01", "2024-01-02", "2024-01-03"],
            "temperature_2m_max": [-3.0, -1.5, 0.2],
        },
    }


def _make_minutely_15_raw():
    return {
        "latitude": 43.65,
        "longitude": -79.38,
        "minutely_15": {
            "time": ["2024-01-01T00:00", "2024-01-01T00:15"],
            "temperature_2m": [-5.1, -5.2],
        },
    }


def _make_current_raw():
    return {
        "latitude": 43.65,
        "longitude": -79.38,
        "current": {
            "time": "2024-01-01T00:00",
            "interval": 900,
            "temperature_2m": -5.1,
        },
    }


# ---------------------------------------------------------------------------
# has_* presence checks
# ---------------------------------------------------------------------------

class TestPresenceChecks:
    def test_has_hourly_returns_true_when_hourly_time_present(self):
        resp = WeatherResponse(_make_hourly_raw())
        assert resp.has_hourly() is True

    def test_has_hourly_returns_false_when_no_hourly_key(self):
        resp = WeatherResponse({"latitude": 1.0, "longitude": 1.0})
        assert resp.has_hourly() is False

    def test_has_daily_returns_true_when_daily_time_present(self):
        resp = WeatherResponse(_make_daily_raw())
        assert resp.has_daily() is True

    def test_has_daily_returns_false_when_no_daily_key(self):
        resp = WeatherResponse({"latitude": 1.0, "longitude": 1.0})
        assert resp.has_daily() is False

    def test_has_minutely_15_returns_true(self):
        resp = WeatherResponse(_make_minutely_15_raw())
        assert resp.has_minutely_15() is True

    def test_has_minutely_15_returns_false_when_absent(self):
        resp = WeatherResponse({"latitude": 1.0, "longitude": 1.0})
        assert resp.has_minutely_15() is False

    def test_has_current_returns_true(self):
        resp = WeatherResponse(_make_current_raw())
        assert resp.has_current() is True

    def test_has_current_returns_false_when_absent(self):
        resp = WeatherResponse({"latitude": 1.0, "longitude": 1.0})
        assert resp.has_current() is False


# ---------------------------------------------------------------------------
# get_* variable name helpers
# ---------------------------------------------------------------------------

class TestVariableNameHelpers:
    def test_get_hourly_excludes_time(self):
        resp = WeatherResponse(_make_hourly_raw())
        names = resp.get_hourly()
        assert "time" not in names
        assert "temperature_2m" in names

    def test_get_hourly_returns_empty_when_no_data(self):
        resp = WeatherResponse({"latitude": 1.0, "longitude": 1.0})
        assert resp.get_hourly() == []

    def test_get_daily_excludes_time(self):
        resp = WeatherResponse(_make_daily_raw())
        names = resp.get_daily()
        assert "time" not in names
        assert "temperature_2m_max" in names

    def test_get_daily_returns_empty_when_no_data(self):
        resp = WeatherResponse({"latitude": 1.0, "longitude": 1.0})
        assert resp.get_daily() == []


# ---------------------------------------------------------------------------
# to_dict
# ---------------------------------------------------------------------------

class TestToDict:
    def test_to_dict_returns_raw_unchanged(self):
        raw = _make_hourly_raw()
        resp = WeatherResponse(raw)
        assert resp.to_dict() is raw


# ---------------------------------------------------------------------------
# to_pandas
# ---------------------------------------------------------------------------

class TestToPandas:
    def test_to_pandas_raises_import_error_when_pandas_unavailable(self):
        raw = _make_hourly_raw()
        resp = WeatherResponse(raw)
        with patch.dict("sys.modules", {"pandas": None}):
            with pytest.raises(ImportError, match="pandas"):
                resp.to_pandas()

    def test_to_pandas_raises_value_error_when_section_empty(self):
        resp = WeatherResponse({"latitude": 1.0, "longitude": 1.0})
        pandas = pytest.importorskip("pandas")
        with pytest.raises(ValueError, match="No data in section"):
            resp.to_pandas("hourly")

    def test_to_pandas_returns_dataframe_with_datetime_index(self):
        pandas = pytest.importorskip("pandas")
        resp = WeatherResponse(_make_hourly_raw())
        df = resp.to_pandas("hourly")
        assert isinstance(df, pandas.DataFrame)
        assert isinstance(df.index, pandas.DatetimeIndex)
        assert "temperature_2m" in df.columns

    def test_to_pandas_daily_section_returns_correct_shape(self):
        pandas = pytest.importorskip("pandas")
        resp = WeatherResponse(_make_daily_raw())
        df = resp.to_pandas("daily")
        assert len(df) == 3
        assert "temperature_2m_max" in df.columns


# ---------------------------------------------------------------------------
# to_numpy
# ---------------------------------------------------------------------------

class TestToNumpy:
    def test_to_numpy_raises_import_error_when_numpy_unavailable(self):
        raw = _make_hourly_raw()
        resp = WeatherResponse(raw)
        with patch.dict("sys.modules", {"numpy": None}):
            with pytest.raises(ImportError, match="numpy"):
                resp.to_numpy()

    def test_to_numpy_returns_dict_with_correct_keys(self):
        numpy = pytest.importorskip("numpy")
        resp = WeatherResponse(_make_hourly_raw())
        result = resp.to_numpy("hourly")
        assert isinstance(result, dict)
        assert "time" in result
        assert "temperature_2m" in result

    def test_to_numpy_time_is_datetime64_array(self):
        numpy = pytest.importorskip("numpy")
        resp = WeatherResponse(_make_hourly_raw())
        result = resp.to_numpy("hourly")
        assert result["time"].dtype == numpy.dtype("datetime64[s]")

    def test_to_numpy_variable_is_float64_array(self):
        numpy = pytest.importorskip("numpy")
        resp = WeatherResponse(_make_hourly_raw())
        result = resp.to_numpy("hourly")
        assert result["temperature_2m"].dtype == numpy.float64

    def test_to_numpy_raises_value_error_when_section_empty(self):
        pytest.importorskip("numpy")
        resp = WeatherResponse({"latitude": 1.0, "longitude": 1.0})
        with pytest.raises(ValueError, match="No data in section"):
            resp.to_numpy("hourly")


# ---------------------------------------------------------------------------
# __repr__
# ---------------------------------------------------------------------------

class TestRepr:
    def test_repr_contains_location_coordinates(self):
        resp = WeatherResponse(_make_hourly_raw())
        text = repr(resp)
        assert "43.6500" in text
        assert "-79.3800" in text

    def test_repr_contains_hourly_section_info(self):
        resp = WeatherResponse(_make_hourly_raw())
        text = repr(resp)
        assert "hourly" in text

    def test_repr_contains_daily_section_info(self):
        resp = WeatherResponse(_make_daily_raw())
        text = repr(resp)
        assert "daily" in text

    def test_repr_shows_no_data_when_empty(self):
        resp = WeatherResponse({})
        text = repr(resp)
        assert "no data" in text

    def test_repr_shows_unknown_location_when_no_coordinates(self):
        resp = WeatherResponse({})
        text = repr(resp)
        assert "?" in text
