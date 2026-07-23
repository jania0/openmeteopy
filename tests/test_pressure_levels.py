"""Tests for params.pressure_levels."""

import sys
import os

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from openmeteopy.params.pressure_levels import (
    pressure_level,
    pressure_levels_range,
    PressureVar,
    PRESSURE_LEVELS,
)
from openmeteopy.core.exceptions import ValidationError


class TestPressureLevel:
    def test_temperature_850hPa_returns_correct_string(self):
        result = pressure_level(PressureVar.TEMPERATURE, 850)
        assert result == "temperature_850hPa"

    def test_wind_speed_500hPa_returns_correct_string(self):
        result = pressure_level(PressureVar.WIND_SPEED, 500)
        assert result == "wind_speed_500hPa"

    def test_relative_humidity_1000hPa(self):
        result = pressure_level(PressureVar.RELATIVE_HUMIDITY, 1000)
        assert result == "relative_humidity_1000hPa"

    def test_geopotential_height_300hPa(self):
        result = pressure_level(PressureVar.GEOPOTENTIAL_HEIGHT, 300)
        assert result == "geopotential_height_300hPa"

    def test_raw_string_variable_works(self):
        result = pressure_level("temperature", 850)
        assert result == "temperature_850hPa"

    def test_invalid_level_raises_validation_error(self):
        with pytest.raises(ValidationError):
            pressure_level(PressureVar.TEMPERATURE, 999)

    def test_level_zero_raises_validation_error(self):
        with pytest.raises(ValidationError):
            pressure_level(PressureVar.TEMPERATURE, 0)

    def test_level_1001_raises_validation_error(self):
        with pytest.raises(ValidationError):
            pressure_level(PressureVar.TEMPERATURE, 1001)


class TestPressureLevelsRange:
    def test_range_500_to_1000_returns_correct_list(self):
        result = pressure_levels_range(PressureVar.TEMPERATURE, 500, 1000)
        # Expected levels between 500 and 1000 hPa inclusive, in PRESSURE_LEVELS order
        expected_levels = [lvl for lvl in PRESSURE_LEVELS if 500 <= lvl <= 1000]
        expected = [f"temperature_{lvl}hPa" for lvl in expected_levels]
        assert result == expected

    def test_range_contains_boundary_levels(self):
        result = pressure_levels_range(PressureVar.TEMPERATURE, 500, 1000)
        assert "temperature_500hPa" in result
        assert "temperature_1000hPa" in result

    def test_range_excludes_levels_outside_bounds(self):
        result = pressure_levels_range(PressureVar.TEMPERATURE, 500, 850)
        assert "temperature_1000hPa" not in result
        assert "temperature_975hPa" not in result
        assert "temperature_300hPa" not in result

    def test_range_single_level_returns_one_item(self):
        result = pressure_levels_range(PressureVar.WIND_SPEED, 850, 850)
        assert result == ["wind_speed_850hPa"]

    def test_range_returns_items_in_pressure_levels_order(self):
        result = pressure_levels_range(PressureVar.TEMPERATURE, 700, 1000)
        # Should follow the order in PRESSURE_LEVELS tuple
        expected_levels = [lvl for lvl in PRESSURE_LEVELS if 700 <= lvl <= 1000]
        assert result == [f"temperature_{lvl}hPa" for lvl in expected_levels]

    def test_range_with_no_matching_levels_returns_empty_list(self):
        # 501–549 contains no valid pressure level
        result = pressure_levels_range(PressureVar.TEMPERATURE, 501, 499)
        assert result == []
