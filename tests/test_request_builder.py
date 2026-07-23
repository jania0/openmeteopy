"""Tests for core.request_builder.RequestBuilder."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from pyopenmeteo.core.request_builder import RequestBuilder


class TestRequestBuilderDropsNoneValues:
    def test_none_value_is_not_in_output(self):
        result = RequestBuilder(a=None).build()
        assert "a" not in result

    def test_none_value_alongside_valid_value(self):
        result = RequestBuilder(a=None, b="hello").build()
        assert "a" not in result
        assert result["b"] == "hello"


class TestRequestBuilderLists:
    def test_list_becomes_comma_separated_string(self):
        result = RequestBuilder(vars=["temperature_2m", "wind_speed_10m"]).build()
        assert result["vars"] == "temperature_2m,wind_speed_10m"

    def test_tuple_becomes_comma_separated_string(self):
        result = RequestBuilder(vars=("a", "b", "c")).build()
        assert result["vars"] == "a,b,c"

    def test_empty_list_is_dropped(self):
        result = RequestBuilder(vars=[]).build()
        assert "vars" not in result

    def test_nested_none_in_list_is_filtered(self):
        result = RequestBuilder(vars=["a", None, "b"]).build()
        assert result["vars"] == "a,b"

    def test_single_item_list(self):
        result = RequestBuilder(models=["best_match"]).build()
        assert result["models"] == "best_match"


class TestRequestBuilderBooleans:
    def test_true_becomes_lowercase_string(self):
        result = RequestBuilder(include_current=True).build()
        assert result["include_current"] == "true"

    def test_false_becomes_lowercase_string(self):
        result = RequestBuilder(include_current=False).build()
        assert result["include_current"] == "false"


class TestRequestBuilderPassthrough:
    def test_integer_passes_through(self):
        result = RequestBuilder(forecast_days=7).build()
        assert result["forecast_days"] == 7

    def test_float_passes_through(self):
        result = RequestBuilder(latitude=43.65).build()
        assert result["latitude"] == 43.65

    def test_string_passes_through(self):
        result = RequestBuilder(timezone="America/Toronto").build()
        assert result["timezone"] == "America/Toronto"


class TestRequestBuilderCombined:
    def test_mixed_kwargs_build_correctly(self):
        result = RequestBuilder(
            latitude=43.65,
            longitude=None,
            hourly=["temperature_2m"],
            current=True,
            forecast_days=3,
        ).build()

        assert result["latitude"] == 43.65
        assert "longitude" not in result
        assert result["hourly"] == "temperature_2m"
        assert result["current"] == "true"
        assert result["forecast_days"] == 3
